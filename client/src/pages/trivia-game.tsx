import { useState, useEffect } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { queryClient } from "@/lib/queryClient";
import { apiRequest } from "@/lib/queryClient";
import { TriviaQuestion, GameState, Answer } from "@shared/schema";
import GameHeader from "@/components/game-header";
import QuestionCard from "@/components/question-card";
import AnswerFeedback from "@/components/answer-feedback";
import GameComplete from "@/components/game-complete";
import GameStats from "@/components/game-stats";
import { Button } from "@/components/ui/button";
import { useToast } from "@/hooks/use-toast";

export default function TriviaGame() {
  const { toast } = useToast();
  
  // Game state
  const [gameState, setGameState] = useState<GameState>({
    currentQuestionIndex: 0,
    score: 0,
    correctAnswers: 0,
    incorrectAnswers: 0,
    currentStreak: 0,
    bestStreak: 0,
    timeRemaining: 60,
    isGameComplete: false,
    selectedAnswer: null,
    isAnswered: false,
  });

  const [showFeedback, setShowFeedback] = useState(false);
  const [isAnswerCorrect, setIsAnswerCorrect] = useState(false);
  const [shuffledQuestions, setShuffledQuestions] = useState<TriviaQuestion[]>([]);

  // Fetch trivia questions
  const { data: questions, isLoading } = useQuery<TriviaQuestion[]>({
    queryKey: ["/api/trivia/questions"],
  });

  // Submit score mutation
  const submitScoreMutation = useMutation({
    mutationFn: async (scoreData: any) => {
      const res = await apiRequest("POST", "/api/trivia/scores", scoreData);
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/trivia/scores"] });
    },
  });

  // Shuffle questions when loaded
  useEffect(() => {
    if (questions && questions.length > 0) {
      const shuffled = [...questions].sort(() => Math.random() - 0.5);
      setShuffledQuestions(shuffled.slice(0, 10)); // Take only 10 questions
    }
  }, [questions]);

  // Timer effect
  useEffect(() => {
    if (gameState.timeRemaining > 0 && !gameState.isAnswered && !gameState.isGameComplete) {
      const timer = setTimeout(() => {
        setGameState(prev => ({
          ...prev,
          timeRemaining: prev.timeRemaining - 1,
        }));
      }, 1000);

      return () => clearTimeout(timer);
    } else if (gameState.timeRemaining === 0 && !gameState.isAnswered) {
      // Time's up, automatically move to next question
      handleTimeUp();
    }
  }, [gameState.timeRemaining, gameState.isAnswered, gameState.isGameComplete]);

  const currentQuestion = shuffledQuestions[gameState.currentQuestionIndex];
  const totalQuestions = shuffledQuestions.length;

  const handleAnswerSelect = (answerId: string) => {
    if (gameState.isAnswered) return;
    
    setGameState(prev => ({
      ...prev,
      selectedAnswer: answerId,
    }));
  };

  const handleSubmitAnswer = () => {
    if (!gameState.selectedAnswer || !currentQuestion) return;

    const isCorrect = gameState.selectedAnswer === currentQuestion.correctAnswerId;
    setIsAnswerCorrect(isCorrect);
    
    const pointsEarned = isCorrect ? currentQuestion.points : 0;
    const newStreak = isCorrect ? gameState.currentStreak + 1 : 0;
    
    setGameState(prev => ({
      ...prev,
      isAnswered: true,
      score: prev.score + pointsEarned,
      correctAnswers: isCorrect ? prev.correctAnswers + 1 : prev.correctAnswers,
      incorrectAnswers: isCorrect ? prev.incorrectAnswers : prev.incorrectAnswers + 1,
      currentStreak: newStreak,
      bestStreak: Math.max(prev.bestStreak, newStreak),
    }));

    setShowFeedback(true);
  };

  const handleTimeUp = () => {
    setIsAnswerCorrect(false);
    setGameState(prev => ({
      ...prev,
      isAnswered: true,
      incorrectAnswers: prev.incorrectAnswers + 1,
      currentStreak: 0,
    }));
    setShowFeedback(true);
  };

  const handleNextQuestion = () => {
    setShowFeedback(false);
    
    if (gameState.currentQuestionIndex + 1 >= totalQuestions) {
      // Game complete
      setGameState(prev => ({
        ...prev,
        isGameComplete: true,
      }));
      
      // Submit final score
      const accuracy = Math.round((gameState.correctAnswers / totalQuestions) * 100);
      submitScoreMutation.mutate({
        totalScore: gameState.score,
        correctAnswers: gameState.correctAnswers,
        incorrectAnswers: gameState.incorrectAnswers,
        totalQuestions: totalQuestions,
        accuracy: accuracy,
        bestStreak: gameState.bestStreak,
        completedAt: new Date().toISOString(),
      });
    } else {
      // Move to next question
      setGameState(prev => ({
        ...prev,
        currentQuestionIndex: prev.currentQuestionIndex + 1,
        selectedAnswer: null,
        isAnswered: false,
        timeRemaining: 60,
      }));
    }
  };

  const handleRestartGame = () => {
    setGameState({
      currentQuestionIndex: 0,
      score: 0,
      correctAnswers: 0,
      incorrectAnswers: 0,
      currentStreak: 0,
      bestStreak: 0,
      timeRemaining: 60,
      isGameComplete: false,
      selectedAnswer: null,
      isAnswered: false,
    });
    setShowFeedback(false);
    
    // Reshuffle questions
    if (questions && questions.length > 0) {
      const shuffled = [...questions].sort(() => Math.random() - 0.5);
      setShuffledQuestions(shuffled.slice(0, 10));
    }
    
    toast({
      title: "Game Restarted",
      description: "Good luck with your new game!",
    });
  };

  const handleSkipQuestion = () => {
    if (gameState.isAnswered) return;
    
    setIsAnswerCorrect(false);
    setGameState(prev => ({
      ...prev,
      isAnswered: true,
      incorrectAnswers: prev.incorrectAnswers + 1,
      currentStreak: 0,
    }));
    setShowFeedback(true);
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-[var(--demon-dark)] flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-[var(--demon-teal)] mx-auto mb-4"></div>
          <p className="text-slate-300 text-lg">Loading Demon Slayer trivia...</p>
        </div>
      </div>
    );
  }

  if (!shuffledQuestions.length) {
    return (
      <div className="min-h-screen bg-[var(--demon-dark)] flex items-center justify-center">
        <div className="text-center">
          <p className="text-slate-300 text-lg">No trivia questions available</p>
          <Button 
            onClick={() => window.location.reload()} 
            className="mt-4 bg-[var(--demon-teal)] text-[var(--demon-dark)]"
            data-testid="button-reload"
          >
            Reload
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[var(--demon-dark)] flex flex-col">
      <GameHeader
        currentQuestion={gameState.currentQuestionIndex + 1}
        totalQuestions={totalQuestions}
        score={gameState.score}
        timeRemaining={gameState.timeRemaining}
        progressPercentage={((gameState.currentQuestionIndex + 1) / totalQuestions) * 100}
      />

      <main className="flex-1 px-4 py-8">
        <div className="max-w-4xl mx-auto">
          <QuestionCard
            question={currentQuestion}
            questionNumber={gameState.currentQuestionIndex + 1}
            selectedAnswer={gameState.selectedAnswer}
            isAnswered={gameState.isAnswered}
            onAnswerSelect={handleAnswerSelect}
            onSubmitAnswer={handleSubmitAnswer}
            onSkipQuestion={handleSkipQuestion}
            canSubmit={!!gameState.selectedAnswer && !gameState.isAnswered}
          />
        </div>
      </main>

      <GameStats
        correctAnswers={gameState.correctAnswers}
        incorrectAnswers={gameState.incorrectAnswers}
        accuracy={totalQuestions > 0 ? Math.round((gameState.correctAnswers / (gameState.correctAnswers + gameState.incorrectAnswers || 1)) * 100) : 0}
        currentStreak={gameState.currentStreak}
        currentQuestion={currentQuestion}
      />

      <AnswerFeedback
        isVisible={showFeedback}
        isCorrect={isAnswerCorrect}
        correctAnswer={currentQuestion?.answers.find((a: Answer) => a.id === currentQuestion.correctAnswerId)}
        pointsEarned={isAnswerCorrect ? currentQuestion?.points || 0 : 0}
        onNextQuestion={handleNextQuestion}
      />

      <GameComplete
        isVisible={gameState.isGameComplete}
        finalScore={gameState.score}
        correctAnswers={gameState.correctAnswers}
        incorrectAnswers={gameState.incorrectAnswers}
        totalQuestions={totalQuestions}
        accuracy={Math.round((gameState.correctAnswers / totalQuestions) * 100)}
        bestStreak={gameState.bestStreak}
        onRestartGame={handleRestartGame}
      />
    </div>
  );
}
