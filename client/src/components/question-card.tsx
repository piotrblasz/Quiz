import { TriviaQuestion, Answer } from "@shared/schema";
import { Button } from "@/components/ui/button";
import { ChevronLeft, Forward, Flame } from "lucide-react";

interface QuestionCardProps {
  question: TriviaQuestion;
  questionNumber: number;
  selectedAnswer: string | null;
  isAnswered: boolean;
  onAnswerSelect: (answerId: string) => void;
  onSubmitAnswer: () => void;
  onSkipQuestion: () => void;
  canSubmit: boolean;
}

export default function QuestionCard({
  question,
  questionNumber,
  selectedAnswer,
  isAnswered,
  onAnswerSelect,
  onSubmitAnswer,
  onSkipQuestion,
  canSubmit,
}: QuestionCardProps) {
  const getDifficultyColor = (difficulty: string) => {
    switch (difficulty) {
      case 'easy':
        return 'bg-green-500';
      case 'medium':
        return 'bg-[var(--demon-orange)]';
      case 'hard':
        return 'bg-[var(--demon-red)]';
      default:
        return 'bg-[var(--demon-orange)]';
    }
  };

  const getAnswerButtonStyle = (answerId: string) => {
    if (!selectedAnswer) {
      return "border-[var(--demon-slate)] hover:border-[var(--demon-teal)] bg-[var(--demon-dark)]/50 hover:bg-[var(--demon-dark)]/80";
    }
    
    if (answerId === selectedAnswer) {
      return "border-[var(--demon-teal)] bg-[var(--demon-teal)]/10";
    }
    
    return "border-[var(--demon-slate)] bg-[var(--demon-dark)]/30";
  };

  return (
    <div className="bg-[var(--demon-slate)] rounded-2xl shadow-2xl overflow-hidden border border-[var(--demon-teal)]/10 mb-8">
      <div className="relative h-64 md:h-80 overflow-hidden">
        <img 
          src={question.imageUrl}
          alt="Demon Slayer scene" 
          className="w-full h-full object-cover"
          onError={(e) => {
            const target = e.target as HTMLImageElement;
            target.src = `data:image/svg+xml;base64,${btoa(`
              <svg width="400" height="300" xmlns="http://www.w3.org/2000/svg">
                <rect width="100%" height="100%" fill="#1E293B"/>
                <text x="50%" y="50%" font-family="Arial" font-size="14" fill="#94A3B8" text-anchor="middle" dy=".3em">
                  Image Not Available
                </text>
              </svg>
            `)}`;
          }}
          data-testid="img-question"
        />
        
        <div className="absolute inset-0 bg-gradient-to-t from-[var(--demon-dark)]/80 via-transparent to-transparent"></div>
        
        <div className="absolute top-4 left-4">
          <div className="bg-[var(--demon-teal)] text-[var(--demon-dark)] px-3 py-1 rounded-full font-bold text-sm">
            Question <span data-testid="text-question-number">{questionNumber}</span>
          </div>
        </div>
        
        <div className="absolute top-4 right-4">
          <div className={`${getDifficultyColor(question.difficulty)} text-white px-3 py-1 rounded-full font-bold text-sm flex items-center`}>
            <Flame className="w-4 h-4 mr-1" />
            <span className="capitalize" data-testid="text-difficulty">{question.difficulty}</span>
          </div>
        </div>
      </div>
      
      <div className="p-6 md:p-8">
        <h2 className="text-xl md:text-2xl font-bold text-white mb-6 leading-relaxed" data-testid="text-question">
          {question.question}
        </h2>
        
        <div className="space-y-4">
          {question.answers.map((answer: Answer) => (
            <button
              key={answer.id}
              onClick={() => onAnswerSelect(answer.id)}
              disabled={isAnswered}
              className={`w-full text-left p-4 rounded-xl border-2 transition-all duration-300 group ${getAnswerButtonStyle(answer.id)}`}
              data-testid={`button-answer-${answer.id.toLowerCase()}`}
            >
              <div className="flex items-center">
                <div className={`w-8 h-8 rounded-full border-2 mr-4 flex items-center justify-center transition-all duration-300 ${
                  answer.id === selectedAnswer 
                    ? 'border-[var(--demon-teal)] bg-[var(--demon-teal)] text-[var(--demon-dark)]'
                    : 'border-[var(--demon-teal)] group-hover:bg-[var(--demon-teal)] group-hover:text-[var(--demon-dark)]'
                }`}>
                  <span className="font-bold">{answer.id}</span>
                </div>
                <span className="font-medium text-slate-100">{answer.text}</span>
              </div>
            </button>
          ))}
        </div>
      </div>

      <div className="px-6 md:px-8 pb-6 md:pb-8">
        <div className="flex justify-between items-center">
          <Button
            variant="outline"
            disabled
            className="px-6 py-3 bg-[var(--demon-slate)] border border-[var(--demon-teal)]/30 text-slate-300 opacity-50 cursor-not-allowed"
            data-testid="button-previous"
          >
            <ChevronLeft className="w-4 h-4 mr-2" />
            Previous
          </Button>
          
          <div className="flex space-x-4">
            <Button
              onClick={onSkipQuestion}
              disabled={isAnswered}
              className="px-6 py-3 bg-[var(--demon-orange)] text-white hover:bg-[var(--demon-orange)]/90"
              data-testid="button-skip"
            >
              <Forward className="w-4 h-4 mr-2" />
              Skip
            </Button>
            
            <Button
              onClick={onSubmitAnswer}
              disabled={!canSubmit}
              className="px-8 py-3 bg-[var(--demon-teal)] text-[var(--demon-dark)] font-bold hover:bg-[var(--demon-teal)]/90 disabled:opacity-50"
              data-testid="button-submit"
            >
              Submit Answer
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
