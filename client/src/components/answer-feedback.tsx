import { Answer } from "@shared/schema";
import { Button } from "@/components/ui/button";
import { Check, X, ChevronRight } from "lucide-react";

interface AnswerFeedbackProps {
  isVisible: boolean;
  isCorrect: boolean;
  correctAnswer?: Answer;
  pointsEarned: number;
  onNextQuestion: () => void;
}

export default function AnswerFeedback({
  isVisible,
  isCorrect,
  correctAnswer,
  pointsEarned,
  onNextQuestion,
}: AnswerFeedbackProps) {
  if (!isVisible) return null;

  return (
    <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-4">
      <div className="bg-[var(--demon-slate)] rounded-2xl p-8 max-w-md w-full border border-[var(--demon-teal)]/20 transform scale-95 transition-all duration-300">
        <div className="text-center">
          <div className={`w-20 h-20 rounded-full flex items-center justify-center mx-auto mb-4 ${
            isCorrect ? 'bg-[var(--demon-success)]' : 'bg-[var(--demon-red)]'
          }`}>
            {isCorrect ? (
              <Check className="text-white text-2xl" />
            ) : (
              <X className="text-white text-2xl" />
            )}
          </div>
          
          <h3 className="text-2xl font-bold text-white mb-2" data-testid="text-feedback-title">
            {isCorrect ? 'Correct!' : 'Incorrect!'}
          </h3>
          
          <p className="text-slate-300 mb-4" data-testid="text-feedback-message">
            {isCorrect 
              ? `Great job! You earned ${pointsEarned} points.`
              : `The correct answer was: ${correctAnswer?.text || 'Unknown'}`
            }
          </p>
          
          <Button 
            onClick={onNextQuestion}
            className="w-full px-6 py-3 bg-[var(--demon-teal)] text-[var(--demon-dark)] font-bold hover:bg-[var(--demon-teal)]/90"
            data-testid="button-next-question"
          >
            Next Question <ChevronRight className="w-4 h-4 ml-2" />
          </Button>
        </div>
      </div>
    </div>
  );
}
