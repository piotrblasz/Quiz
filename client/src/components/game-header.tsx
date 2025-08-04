import { Sword, Star, ListEnd, Clock } from "lucide-react";

interface GameHeaderProps {
  currentQuestion: number;
  totalQuestions: number;
  score: number;
  timeRemaining: number;
  progressPercentage: number;
}

export default function GameHeader({
  currentQuestion,
  totalQuestions,
  score,
  timeRemaining,
  progressPercentage,
}: GameHeaderProps) {
  const formatTime = (seconds: number) => {
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = seconds % 60;
    return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`;
  };

  return (
    <header className="bg-[var(--demon-slate)] border-b border-[var(--demon-teal)]/20 px-4 py-6">
      <div className="max-w-4xl mx-auto flex justify-between items-center">
        <div className="flex items-center space-x-4">
          <Sword className="text-[var(--demon-teal)] text-2xl" />
          <h1 className="text-2xl font-bold text-white" data-testid="text-game-title">
            Demon Slayer Trivia
          </h1>
        </div>
        
        <div className="flex items-center space-x-6">
          <div className="flex items-center space-x-2">
            <Star className="text-[var(--demon-orange)]" />
            <span className="font-semibold" data-testid="text-score">
              {score}
            </span>
            <span className="text-slate-400">pts</span>
          </div>
          
          <div className="flex items-center space-x-2">
            <ListEnd className="text-[var(--demon-teal)]" />
            <span className="font-semibold" data-testid="text-current-question">
              {currentQuestion}
            </span>
            <span className="text-slate-400">
              / <span data-testid="text-total-questions">{totalQuestions}</span>
            </span>
          </div>
          
          <div className="flex items-center space-x-2">
            <Clock className="text-[var(--demon-orange)]" />
            <span 
              className={`font-semibold ${timeRemaining <= 10 ? 'text-[var(--demon-red)]' : 'text-[var(--demon-orange)]'}`}
              data-testid="text-timer"
            >
              {formatTime(timeRemaining)}
            </span>
          </div>
        </div>
      </div>
      
      <div className="max-w-4xl mx-auto mt-4">
        <div className="w-full bg-[var(--demon-dark)] rounded-full h-2">
          <div 
            className="bg-gradient-to-r from-[var(--demon-teal)] to-[var(--demon-orange)] h-2 rounded-full transition-all duration-500 ease-out"
            style={{ width: `${Math.min(progressPercentage, 100)}%` }}
            data-testid="progress-bar"
          />
        </div>
      </div>
    </header>
  );
}
