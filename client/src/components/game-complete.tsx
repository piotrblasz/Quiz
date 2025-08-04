import { Button } from "@/components/ui/button";
import { Trophy, RotateCcw, Share, Home } from "lucide-react";

interface GameCompleteProps {
  isVisible: boolean;
  finalScore: number;
  correctAnswers: number;
  incorrectAnswers: number;
  totalQuestions: number;
  accuracy: number;
  bestStreak: number;
  onRestartGame: () => void;
}

export default function GameComplete({
  isVisible,
  finalScore,
  correctAnswers,
  incorrectAnswers,
  totalQuestions,
  accuracy,
  bestStreak,
  onRestartGame,
}: GameCompleteProps) {
  if (!isVisible) return null;

  const handleShareResults = () => {
    const text = `I just scored ${finalScore} points on Demon Slayer Trivia! ${accuracy}% accuracy with ${correctAnswers}/${totalQuestions} correct answers!`;
    
    if (navigator.share) {
      navigator.share({
        title: 'Demon Slayer Trivia Results',
        text: text,
        url: window.location.href,
      });
    } else {
      navigator.clipboard.writeText(text);
      // You could show a toast here indicating the text was copied
    }
  };

  return (
    <div className="fixed inset-0 bg-black/90 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className="bg-[var(--demon-slate)] rounded-2xl p-8 max-w-2xl w-full border border-[var(--demon-teal)]/20">
        <div className="text-center">
          <div className="mb-8">
            <div className="w-32 h-32 bg-gradient-to-r from-[var(--demon-teal)] to-[var(--demon-orange)] rounded-full flex items-center justify-center mx-auto mb-6">
              <Trophy className="text-white text-4xl" />
            </div>
            <h2 className="text-3xl font-bold text-white mb-2" data-testid="text-game-complete-title">
              Game Complete!
            </h2>
            <p className="text-slate-300">You've mastered the Demon Slayer trivia</p>
          </div>
          
          <div className="bg-[var(--demon-dark)] rounded-xl p-6 mb-8">
            <div className="text-6xl font-bold text-[var(--demon-teal)] mb-2" data-testid="text-final-score">
              {finalScore}
            </div>
            <div className="text-slate-400">Total Points</div>
          </div>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
            <div className="bg-[var(--demon-dark)] rounded-lg p-4">
              <div className="text-2xl font-bold text-[var(--demon-success)]" data-testid="text-correct-count">
                {correctAnswers}
              </div>
              <div className="text-xs text-slate-400">Correct</div>
            </div>
            <div className="bg-[var(--demon-dark)] rounded-lg p-4">
              <div className="text-2xl font-bold text-[var(--demon-red)]" data-testid="text-incorrect-count">
                {incorrectAnswers}
              </div>
              <div className="text-xs text-slate-400">Wrong</div>
            </div>
            <div className="bg-[var(--demon-dark)] rounded-lg p-4">
              <div className="text-2xl font-bold text-[var(--demon-teal)]" data-testid="text-accuracy">
                {accuracy}%
              </div>
              <div className="text-xs text-slate-400">Accuracy</div>
            </div>
            <div className="bg-[var(--demon-dark)] rounded-lg p-4">
              <div className="text-2xl font-bold text-[var(--demon-orange)]" data-testid="text-best-streak">
                {bestStreak}
              </div>
              <div className="text-xs text-slate-400">Best Streak</div>
            </div>
          </div>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Button
              onClick={onRestartGame}
              className="px-8 py-3 bg-[var(--demon-teal)] text-[var(--demon-dark)] font-bold hover:bg-[var(--demon-teal)]/90"
              data-testid="button-restart"
            >
              <RotateCcw className="w-4 h-4 mr-2" />
              Play Again
            </Button>
            
            <Button
              onClick={handleShareResults}
              className="px-8 py-3 bg-[var(--demon-orange)] text-white font-bold hover:bg-[var(--demon-orange)]/90"
              data-testid="button-share"
            >
              <Share className="w-4 h-4 mr-2" />
              Share Score
            </Button>
            
            <Button
              onClick={() => window.location.reload()}
              variant="outline"
              className="px-8 py-3 bg-[var(--demon-slate)] border border-[var(--demon-teal)]/30 text-slate-300 hover:bg-[var(--demon-dark)]"
              data-testid="button-main-menu"
            >
              <Home className="w-4 h-4 mr-2" />
              Main Menu
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
