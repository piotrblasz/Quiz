import { sql } from "drizzle-orm";
import { pgTable, text, varchar, integer, boolean, jsonb } from "drizzle-orm/pg-core";
import { createInsertSchema } from "drizzle-zod";
import { z } from "zod";

export const triviaQuestions = pgTable("trivia_questions", {
  id: varchar("id").primaryKey().default(sql`gen_random_uuid()`),
  question: text("question").notNull(),
  imageUrl: text("image_url").notNull(),
  answers: jsonb("answers").notNull(), // Array of {id: string, text: string}
  correctAnswerId: varchar("correct_answer_id").notNull(),
  difficulty: varchar("difficulty").notNull().default("medium"), // easy, medium, hard
  category: varchar("category").notNull().default("characters"), // characters, scenes, techniques
  points: integer("points").notNull().default(100),
});

export const gameScores = pgTable("game_scores", {
  id: varchar("id").primaryKey().default(sql`gen_random_uuid()`),
  totalScore: integer("total_score").notNull().default(0),
  correctAnswers: integer("correct_answers").notNull().default(0),
  incorrectAnswers: integer("incorrect_answers").notNull().default(0),
  totalQuestions: integer("total_questions").notNull(),
  accuracy: integer("accuracy").notNull().default(0), // percentage
  bestStreak: integer("best_streak").notNull().default(0),
  completedAt: text("completed_at").notNull(),
});

export const insertTriviaQuestionSchema = createInsertSchema(triviaQuestions).omit({
  id: true,
});

export const insertGameScoreSchema = createInsertSchema(gameScores).omit({
  id: true,
});

export type InsertTriviaQuestion = z.infer<typeof insertTriviaQuestionSchema>;
export type TriviaQuestion = typeof triviaQuestions.$inferSelect;
export type InsertGameScore = z.infer<typeof insertGameScoreSchema>;
export type GameScore = typeof gameScores.$inferSelect;

// Answer type for frontend use
export type Answer = {
  id: string;
  text: string;
};

// Game state type for frontend
export type GameState = {
  currentQuestionIndex: number;
  score: number;
  correctAnswers: number;
  incorrectAnswers: number;
  currentStreak: number;
  bestStreak: number;
  timeRemaining: number;
  isGameComplete: boolean;
  selectedAnswer: string | null;
  isAnswered: boolean;
};
