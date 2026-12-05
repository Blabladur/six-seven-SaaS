# six-seven-SaaS

> **AI-powered habit tracker and accountability companion designed to turn daily routines into long-term consistency.**

## Overview

`six-seven-SaaS` is a minimalist web application that helps builders, creators, and busy professionals track daily habits, maintain streaks, and understand their behavioral patterns. Instead of rigid notifications, it uses the xAI Grok API to analyze check-in notes, spot drop-off triggers, and suggest realistic adjustments to daily routines.

Currently in active MVP development.

## Key Features

- **Frictionless Habit Tracking:** Create daily or weekly habits, log completions in one click, and monitor active streaks.
- **AI Accountability Coach:** Powered by Grok API to review weekly progress, identify why certain habits slip, and recommend smaller, sustainable targets.
- **Context-Aware Check-Ins:** Attach short notes to daily logs (e.g., energy level, blockers) so the AI can correlate mood and workload with consistency.
- **Visual Progress Heatmaps:** Clean dashboard with completion rates, streak history, and weekly consistency scores.

## Tech Stack

- **Frontend:** Next.js, TypeScript, Tailwind CSS
- **Backend:** Python (FastAPI)
- **AI Engine:** xAI API (Grok)
- **Database:** PostgreSQL / Supabase

## Getting Started

1. **Clone the repository**

       git clone https://github.com/Blabladur/six-seven-SaaS.git
       cd six-seven-SaaS

2. **Install dependencies**

       npm install

3. **Configure environment variables**
   Create a `.env` file in the root directory:

       XAI_API_KEY=your_xai_api_key
       DATABASE_URL=your_database_url

4. **Run locally**

       npm run dev

## Roadmap

- [x] Repository setup & core habit tracking logic
- [ ] Grok API integration for weekly habit insights
- [ ] User authentication & cloud sync
- [ ] Public MVP launch

## License

MIT
