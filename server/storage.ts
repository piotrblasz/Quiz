import { type TriviaQuestion, type InsertTriviaQuestion, type GameScore, type InsertGameScore } from "@shared/schema";
import { randomUUID } from "crypto";

export interface IStorage {
  // Trivia Questions
  getTriviaQuestions(): Promise<TriviaQuestion[]>;
  getTriviaQuestionById(id: string): Promise<TriviaQuestion | undefined>;
  createTriviaQuestion(question: InsertTriviaQuestion): Promise<TriviaQuestion>;
  
  // Game Scores
  getGameScores(): Promise<GameScore[]>;
  createGameScore(score: InsertGameScore): Promise<GameScore>;
  getTopScores(limit?: number): Promise<GameScore[]>;
}

export class MemStorage implements IStorage {
  private triviaQuestions: Map<string, TriviaQuestion>;
  private gameScores: Map<string, GameScore>;

  constructor() {
    this.triviaQuestions = new Map();
    this.gameScores = new Map();
    this.initializeDemoQuestions();
  }

  private initializeDemoQuestions() {
    const demoQuestions: Omit<TriviaQuestion, "id">[] = [
      {
        question: "What is the name of Tanjiro's breathing technique that he first learned?",
        imageUrl: "https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Water Breathing" },
          { id: "B", text: "Flame Breathing" },
          { id: "C", text: "Sun Breathing" },
          { id: "D", text: "Thunder Breathing" }
        ],
        correctAnswerId: "A",
        difficulty: "easy",
        category: "techniques",
        points: 100
      },
      {
        question: "Who is known as the Flame Hashira?",
        imageUrl: "https://images.unsplash.com/photo-1613376023733-0a73315d9b06?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Giyu Tomioka" },
          { id: "B", text: "Kyojuro Rengoku" },
          { id: "C", text: "Tengen Uzui" },
          { id: "D", text: "Sanemi Shinazugawa" }
        ],
        correctAnswerId: "B",
        difficulty: "medium",
        category: "characters",
        points: 150
      },
      {
        question: "What is the name of Nezuko's demon art technique?",
        imageUrl: "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Blood Demon Art: Exploding Blood" },
          { id: "B", text: "Blood Demon Art: Ice Crystals" },
          { id: "C", text: "Blood Demon Art: Pyrokinesis" },
          { id: "D", text: "Blood Demon Art: Size Manipulation" }
        ],
        correctAnswerId: "A",
        difficulty: "hard",
        category: "techniques",
        points: 200
      },
      {
        question: "Which demon is known as the Upper Moon One?",
        imageUrl: "https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Akaza" },
          { id: "B", text: "Kokushibo" },
          { id: "C", text: "Douma" },
          { id: "D", text: "Gyutaro" }
        ],
        correctAnswerId: "B",
        difficulty: "hard",
        category: "characters",
        points: 200
      },
      {
        question: "What is the name of Zenitsu's Thunder Breathing technique?",
        imageUrl: "https://images.unsplash.com/photo-1618336753974-aae8e04506aa?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Thunderclap and Flash" },
          { id: "B", text: "Lightning Strike" },
          { id: "C", text: "Electric Slash" },
          { id: "D", text: "Thunder Roar" }
        ],
        correctAnswerId: "A",
        difficulty: "medium",
        category: "techniques",
        points: 150
      },
      {
        question: "Where does the Final Selection take place?",
        imageUrl: "https://images.unsplash.com/photo-1578321272176-b7bbc0679853?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Mount Sagiri" },
          { id: "B", text: "Mount Fujikasane" },
          { id: "C", text: "Mount Natagumo" },
          { id: "D", text: "Infinity Castle" }
        ],
        correctAnswerId: "B",
        difficulty: "easy",
        category: "scenes",
        points: 100
      },
      {
        question: "What is the name of Inosuke's fighting style?",
        imageUrl: "https://images.unsplash.com/photo-1601850494422-3cf14624b0b3?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Beast Breathing" },
          { id: "B", text: "Wild Breathing" },
          { id: "C", text: "Animal Breathing" },
          { id: "D", text: "Feral Breathing" }
        ],
        correctAnswerId: "A",
        difficulty: "easy",
        category: "techniques",
        points: 100
      },
      {
        question: "Who is the creator of all demons?",
        imageUrl: "https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Upper Moon One" },
          { id: "B", text: "Muzan Kibutsuji" },
          { id: "C", text: "Kokushibo" },
          { id: "D", text: "Tamayo" }
        ],
        correctAnswerId: "B",
        difficulty: "easy",
        category: "characters",
        points: 100
      },
      {
        question: "What is the name of the Insect Hashira?",
        imageUrl: "https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Mitsuri Kanroji" },
          { id: "B", text: "Shinobu Kocho" },
          { id: "C", text: "Kanae Kocho" },
          { id: "D", text: "Aoi Kanzaki" }
        ],
        correctAnswerId: "B",
        difficulty: "medium",
        category: "characters",
        points: 150
      },
      {
        question: "What is the most powerful breathing technique?",
        imageUrl: "https://images.unsplash.com/photo-1613376023733-0a73315d9b06?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&h=800",
        answers: [
          { id: "A", text: "Water Breathing" },
          { id: "B", text: "Flame Breathing" },
          { id: "C", text: "Sun Breathing" },
          { id: "D", text: "Moon Breathing" }
        ],
        correctAnswerId: "C",
        difficulty: "hard",
        category: "techniques",
        points: 200
      }
    ];

    demoQuestions.forEach(question => {
      const id = randomUUID();
      this.triviaQuestions.set(id, { ...question, id });
    });
  }

  async getTriviaQuestions(): Promise<TriviaQuestion[]> {
    return Array.from(this.triviaQuestions.values());
  }

  async getTriviaQuestionById(id: string): Promise<TriviaQuestion | undefined> {
    return this.triviaQuestions.get(id);
  }

  async createTriviaQuestion(insertQuestion: InsertTriviaQuestion): Promise<TriviaQuestion> {
    const id = randomUUID();
    const question: TriviaQuestion = { ...insertQuestion, id };
    this.triviaQuestions.set(id, question);
    return question;
  }

  async getGameScores(): Promise<GameScore[]> {
    return Array.from(this.gameScores.values());
  }

  async createGameScore(insertScore: InsertGameScore): Promise<GameScore> {
    const id = randomUUID();
    const score: GameScore = { ...insertScore, id };
    this.gameScores.set(id, score);
    return score;
  }

  async getTopScores(limit = 10): Promise<GameScore[]> {
    const scores = Array.from(this.gameScores.values());
    return scores
      .sort((a, b) => b.totalScore - a.totalScore)
      .slice(0, limit);
  }
}

export const storage = new MemStorage();
