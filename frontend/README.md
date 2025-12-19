# Frontend

Next.js frontend for the Regulatory Alert System.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Set up environment variables:
```bash
cp .env.example .env.local
# Edit .env.local if needed
```

3. Run the development server:
```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Home page
│   └── globals.css          # Global styles
├── components/              # Reusable components
│   ├── upload/             # Upload-related components
│   ├── preview/            # Preview components
│   └── ui/                 # UI primitives
├── lib/                    # Utilities and helpers
├── types/                  # TypeScript type definitions
└── public/                 # Static assets
```

## Building for Production

```bash
npm run build
npm start
```

## Features

- PDF upload with drag-and-drop
- Document metadata form
- Real-time preview of extracted information
- Slack channel selection
- Responsive design with Tailwind CSS
