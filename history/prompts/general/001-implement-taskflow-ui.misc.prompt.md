---
id: 001
title: Implement TaskFlow High-Contrast Frontend UI
stage: misc
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: none
labels: [frontend, ui, nextjs, tailwind, high-contrast]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - frontend/tailwind.config.js
  - frontend/src/app/globals.css
  - frontend/src/app/layout.tsx
  - frontend/src/app/page.tsx
  - frontend/src/app/tasks/page.tsx
  - frontend/src/app/tasks/layout.tsx
  - frontend/src/components/ui/button.tsx
  - frontend/src/components/ui/card.tsx
  - frontend/src/components/ui/badge.tsx
  - frontend/src/components/landing/Navbar.tsx
  - frontend/src/components/landing/Hero.tsx
  - frontend/src/components/landing/Features.tsx
  - frontend/src/components/landing/CTA.tsx
  - frontend/src/components/dashboard/Sidebar.tsx
  - frontend/src/components/dashboard/TopBar.tsx
  - frontend/src/components/TaskItem.tsx
  - frontend/src/components/TaskFilters.tsx
  - frontend/src/components/TaskForm.tsx
  - frontend/src/components/TaskList.tsx
tests:
  - none
---

## Prompt

You are an expert Next.js 14 (App Router) developer using Tailwind CSS v3+, shadcn/ui components, and modern best practices. Create a complete, production-ready frontend for a task management web app called "TaskFlow" – a simple, powerful todo app to organize life and stay productive.

The entire UI must use a bold, high-contrast color scheme:
- Primary accent color: Vibrant Yellow (#FFD700 or similar golden yellow)
- Backgrounds: Mostly Black (#000000) or very dark gray (#121212) for a sleek dark mode feel
- Text: White or light gray on dark backgrounds, black on yellow accents
- Buttons/accents: Yellow background with black text, or black background with yellow text/borders
- Overall: Modern, minimalist, professional – think premium productivity apps like Todoist or Notion but with strong yellow-black branding (inspired by Bumble or warning-sign energy but elegant).

Structure the landing page exactly like this layout (from top to bottom):

1. **Hero Section** (full viewport height, like the first reference image):
   - Fixed navbar at top: Logo "TaskFlow" on left (with yellow icon, perhaps a checklist or flow arrow), right side: "Sign In" link and prominent "Get Started" button (yellow background, black text, rounded).
   - Centered content:
     - Small badge/subtitle: "Simple & Powerful Task Management" (in a light yellow rounded pill).
     - Large heading: "Organize your life with TaskFlow" – "TaskFlow" in bold yellow.
     - Subheading paragraph: "The simplest way to manage your tasks and stay productive. Create, organize, and complete your todos with ease."
     - Primary CTA button below: "Start Free Today" (large yellow button with black text).
   - Background: Subtle gradient (black to dark gray) with a faint abstract blob or wave in yellow tones for depth.

2. **Features/Middle Section** (like the third reference image):
   - Section title: "Everything you need to stay organized"
   - Subtitle: "Simple features that help you focus on what matters most."
   - Three horizontal feature cards (in a row on desktop, stacked on mobile):
     - Card 1: Yellow plus icon, title "Quick Task Creation", description "Add tasks in seconds with our intuitive interface. Just type and save."
     - Card 2: Yellow checkmark/circle icon, title "Track Progress", description "Mark tasks complete and see your productivity at a glance."
     - Card 3: Yellow lock icon, title "Secure & Private", description "Your data is encrypted and secure. Access from any device."
   - Cards: Dark background, subtle border/shadow, yellow icons and accents, rounded corners.

3. **CTA/Footer Section** (like the second reference image):
   - Full-width section with yellow-to-black gradient background or solid yellow.
   - Centered card (rounded, dark background with yellow border):
     - Heading: "Ready to get organized?"
     - Subtext: "Join thousands of users who have simplified their task management with TaskFlow."
     - Prominent button: "Create Free Account" (yellow, large, with right arrow icon).

Additional requirements:
- Fully responsive (mobile, tablet, desktop).
- Use shadcn/ui components where possible (Button, Card, Badge, etc.).
- Smooth animations on hover/scroll (use framer-motion or Tailwind transitions).
- Include a simple footer at the very bottom if needed (with copyright and links).
- After the landing page, also create the main authenticated dashboard layout:
  - Sidebar on left (black background, yellow accents) with: Logo, Home, Tasks, Completed, Settings, Logout.
  - Main area: Task list with add task input, filters, searchable tasks, checkboxes, delete/edit.
  - Top bar with user profile and notifications.
- Make it look premium and modern – clean typography (use Inter or system fonts), ample spacing, subtle shadows.

Output the complete code structure:
- Folder structure (app router).
- All necessary components (Hero, Features, CTA, Navbar, Sidebar, Dashboard, etc.).
- Tailwind config extensions for custom colors (yellow-500 as primary).
- Full code for page.tsx, layout.tsx, and key components.

Make it beautiful, pixel-perfect, and ready to deploy on Vercel.

## Response snapshot

The UI was implemented with Next.js 14, Tailwind CSS, and Framer Motion. Key highlights include:
- Refined Tailwind configuration with custom primary yellow theme.
- High-contrast landing page with Hero, Features, and CTA sections.
- Authenticated dashboard layout with Sidebar and TopBar.
- Modular component architecture for both public and private UI.

## Outcome

- ✅ Impact: Implemented complete frontend visual identity and functional layouts for TaskFlow.
- 🧪 Tests: none
- 📁 Files: 19 files created/updated
- 🔁 Next prompts: Implement backend API for task persistence and authentication logic on frontend.
- 🧠 Reflection: The high-contrast yellow/black palette creates a strong, professional product feel. Using Framer Motion for simple entrance animations significantly elevates the "premium" feel.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): none
