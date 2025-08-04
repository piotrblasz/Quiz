import type { Express } from "express";
import { createServer, type Server } from "http";
import { storage } from "./storage";
import { insertGameScoreSchema } from "@shared/schema";
import { z } from "zod";

export async function registerRoutes(app: Express): Promise<Server> {
  // Get all trivia questions
  app.get("/api/trivia/questions", async (req, res) => {
    try {
      const questions = await storage.getTriviaQuestions();
      res.json(questions);
    } catch (error) {
      res.status(500).json({ message: "Failed to fetch trivia questions" });
    }
  });

  // Get a specific trivia question by ID
  app.get("/api/trivia/questions/:id", async (req, res) => {
    try {
      const { id } = req.params;
      const question = await storage.getTriviaQuestionById(id);
      
      if (!question) {
        return res.status(404).json({ message: "Question not found" });
      }
      
      res.json(question);
    } catch (error) {
      res.status(500).json({ message: "Failed to fetch trivia question" });
    }
  });

  // Submit game score
  app.post("/api/trivia/scores", async (req, res) => {
    try {
      const validatedData = insertGameScoreSchema.parse(req.body);
      const score = await storage.createGameScore(validatedData);
      res.status(201).json(score);
    } catch (error) {
      if (error instanceof z.ZodError) {
        return res.status(400).json({ 
          message: "Invalid score data", 
          errors: error.errors 
        });
      }
      res.status(500).json({ message: "Failed to save score" });
    }
  });

  // Get top scores
  app.get("/api/trivia/scores/top", async (req, res) => {
    try {
      const limit = req.query.limit ? parseInt(req.query.limit as string) : 10;
      const topScores = await storage.getTopScores(limit);
      res.json(topScores);
    } catch (error) {
      res.status(500).json({ message: "Failed to fetch top scores" });
    }
  });

  // Get all scores
  app.get("/api/trivia/scores", async (req, res) => {
    try {
      const scores = await storage.getGameScores();
      res.json(scores);
    } catch (error) {
      res.status(500).json({ message: "Failed to fetch scores" });
    }
  });

  const httpServer = createServer(app);
  return httpServer;
}
