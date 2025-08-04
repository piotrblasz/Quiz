import { TriviaQuestion } from "@shared/schema";
import { BarChart3 } from "lucide-react";

interface GameStatsProps {
  correctAnswers: number;
  incorrectAnswers: number;
  accuracy: number;
  currentStreak: number;
  currentQuestion?: TriviaQuestion;
}

export default function GameStats({
  correctAnswers,
  incorrectAnswers,
  accuracy,
  currentStreak,
  currentQuestion,
}: GameStatsProps) {
  return (
    <aside className="hidden lg:block fixed right-4 top-1/2 transform -translate-y-1/2 w-64">
      <div className="bg-[var(--demon-slate)] rounded-2xl p-6 border border-[var(--demon-teal)]/10">
        <h3 className="text-lg font-bold text-white mb-4 flex items-center">
          <BarChart3 className="text-[var(--demon-teal)] mr-2" />
          Game Stats
        </h3>
        
        <div className="space-y-4">
          <div className="flex justify-between items-center">
            <span className="text-slate-400">Correct Answers</span>
            <span className="font-bold text-[var(--demon-success)]" data-testid="text-stats-correct">
              {correctAnswers}
            </span>
          </div>
          
          <div className="flex justify-between items-center">
            <span className="text-slate-400">Wrong Answers</span>
            <span className="font-bold text-[var(--demon-red)]" data-testid="text-stats-incorrect">
              {incorrectAnswers}
            </span>
          </div>
          
          <div className="flex justify-between items-center">
            <span className="text-slate-400">Accuracy</span>
            <span className="font-bold text-[var(--demon-teal)]" data-testid="text-stats-accuracy">
              {accuracy}%
            </span>
          </div>
          
          <div className="flex justify-between items-center">
            <span className="text-slate-400">Streak</span>
            <span className="font-bold text-[var(--demon-orange)]" data-testid="text-stats-streak">
              {currentStreak} {currentStreak > 0 ? '🔥' : ''}
            </span>
          </div>
        </div>
        
        {currentQuestion && (
          <div className="mt-6 pt-6 border-t border-[var(--demon-teal)]/20">
            <h4 className="text-sm font-bold text-white mb-3">Current Topic</h4>
            <img 
              src={currentQuestion.imageUrl}
              alt="Current question topic" 
              className="w-full h-24 object-cover rounded-lg"
              onError={(e) => {
                const target = e.target as HTMLImageElement;
                target.src = `data:image/svg+xml;base64,${btoa(`
                  <svg width="300" height="96" xmlns="http://www.w3.org/2000/svg">
                    <rect width="100%" height="100%" fill="#1E293B"/>
                    <text x="50%" y="50%" font-family="Arial" font-size="12" fill="#94A3B8" text-anchor="middle" dy=".3em">
                      No Image
                    </text>
                  </svg>
                `)}`;
              }}
              data-testid="img-current-topic"
            />
            <p className="text-xs text-slate-400 mt-2 capitalize" data-testid="text-current-category">
              {currentQuestion.category}
            </p>
          </div>
        )}
      </div>
    </aside>
  );
}
