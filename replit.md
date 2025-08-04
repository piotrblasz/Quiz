# Demon Slayer Trivia Game

## Overview

This is a full-stack trivia game application themed around the popular anime/manga series Demon Slayer. The application features an interactive quiz interface where users can answer multiple-choice questions about Demon Slayer characters, techniques, and story elements. Players can track their scores, view real-time statistics, and compete for high scores. The game provides immediate feedback after each answer and displays comprehensive results at the end.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript for type-safe component development
- **Build Tool**: Vite for fast development and optimized production builds
- **Routing**: Wouter for lightweight client-side routing
- **State Management**: React hooks for local state, TanStack Query for server state management
- **UI Components**: Radix UI primitives with shadcn/ui component library for consistent, accessible design
- **Styling**: Tailwind CSS with custom CSS variables for theming and responsive design
- **Theme**: Custom Demon Slayer-inspired dark theme with teal, orange, and red accent colors

### Backend Architecture
- **Runtime**: Node.js with Express.js framework
- **Language**: TypeScript for full-stack type safety
- **API Design**: RESTful endpoints following conventional HTTP methods
- **Data Storage**: In-memory storage with interface for future database integration
- **Validation**: Zod schemas for request/response validation and type inference
- **Development**: Hot module replacement with Vite middleware integration

### Data Layer
- **ORM**: Drizzle ORM configured for PostgreSQL with type-safe database operations
- **Schema**: Centralized schema definitions in shared directory for client/server consistency
- **Migrations**: Drizzle migrations for database version control
- **Connection**: Neon serverless database integration for PostgreSQL hosting

### Component Architecture
- **Game Flow**: Modular components for different game states (header, question card, feedback, completion)
- **UI Library**: Comprehensive component library with variants for buttons, cards, dialogs, and form elements
- **Accessibility**: Built-in ARIA attributes and keyboard navigation support
- **Responsive Design**: Mobile-first approach with tablet and desktop optimizations

### Development Environment
- **Replit Integration**: Custom plugins for development banner and error handling
- **TypeScript**: Strict configuration with path mapping for clean imports
- **Code Quality**: ESM modules throughout the application
- **Asset Management**: Centralized asset handling with Vite resolver

## External Dependencies

### Database & ORM
- **Neon Database**: Serverless PostgreSQL for production data storage
- **Drizzle ORM**: Type-safe database operations and schema management
- **Drizzle Kit**: Database migration and schema synchronization tools

### UI & Styling
- **Radix UI**: Headless UI primitives for accessibility and behavior
- **Tailwind CSS**: Utility-first CSS framework for rapid styling
- **Class Variance Authority**: Component variant management
- **Lucide React**: Consistent icon library for UI elements

### Development Tools
- **TanStack Query**: Server state management with caching and synchronization
- **React Hook Form**: Form management with validation
- **Wouter**: Minimal routing library for single-page application navigation
- **Date-fns**: Date manipulation and formatting utilities

### Build & Development
- **Vite**: Build tool with hot module replacement and optimization
- **ESBuild**: Fast JavaScript bundler for production builds
- **TSX**: TypeScript execution for development server
- **PostCSS**: CSS processing with Tailwind and Autoprefixer

### Validation & Types
- **Zod**: Runtime type validation and schema generation
- **TypeScript**: Static type checking and IDE support
- **Drizzle Zod**: Integration between Drizzle schemas and Zod validation