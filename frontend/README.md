# Frontend Setup Guide

## Prerequisites

-   Node.js 18 or higher
-   npm or yarn package manager

## Installation Steps

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
npm install
```

Or with yarn:

```bash
yarn install
```

### 3. Start Development Server

```bash
npm run dev
```

The application will start on http://localhost:5173

## Verify Installation

Open your browser and navigate to:

```
http://localhost:5173
```

You should see the MCP Task Analytics chat interface.

## Development Workflow

### Running Development Server

```bash
npm run dev
```

Features:

-   Hot Module Replacement (HMR)
-   Fast refresh for Vue components
-   TypeScript type checking
-   Proxy to backend API

### Building for Production

```bash
npm run build
```

Output will be in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
```

### Type Checking

```bash
npm run type-check
```

## Project Structure

```
frontend/
├── src/
│   ├── components/          # Vue components
│   │   ├── ChatInterface.vue
│   │   ├── MessageList.vue
│   │   ├── QueryInput.vue
│   │   ├── AnalyticsDisplay.vue
│   │   ├── EvaluationCard.vue
│   │   └── LoadingIndicator.vue
│   ├── composables/         # Composition API logic
│   │   ├── useChat.js
│   │   └── useAnalytics.js
│   ├── services/            # API services
│   │   └── api.js
│   ├── App.vue              # Root component
│   └── main.js              # Entry point
├── public/                  # Static assets
├── index.html               # HTML template
├── vite.config.js           # Vite configuration
└── package.json             # Dependencies
```

## Configuration

### Vite Configuration

The `vite.config.ts` file includes:

-   Vue plugin
-   Path aliases (`@` → `./src`)
-   API proxy to backend (port 8000)
-   WebSocket proxy

### TypeScript Configuration

TypeScript is configured for:

-   Vue 3 support
-   Strict type checking
-   Path aliases
-   DOM types

## Features

### Chat Interface

-   Real-time WebSocket communication
-   Message history
-   Auto-scroll to latest message
-   Connection status indicator

### Analytics Display

-   Interactive charts (Chart.js)
-   Summary statistics
-   Responsive grid layout
-   Smooth animations

### Team Evaluation

-   Member comparison cards
-   Performance metrics
-   Visual progress indicators
-   Top performer highlighting

## Styling

The application uses:

-   **Modern CSS** with custom properties
-   **Gradients** for visual appeal
-   **Glassmorphism** effects
-   **Smooth animations** and transitions
-   **Responsive design** for mobile/tablet
-   **Inter font** from Google Fonts

## Troubleshooting

### Port Already in Use

Change the port in `vite.config.ts`:

```typescript
export default defineConfig({
    server: {
        port: 3000, // Change to your preferred port
    },
});
```

### Backend Connection Issues

Verify backend is running on port 8000:

```bash
curl http://localhost:8000/api/health
```

Check proxy configuration in `vite.config.ts`.

### WebSocket Connection Failed

Ensure:

1. Backend is running
2. WebSocket endpoint is correct (`/api/ws/chat`)
3. No firewall blocking WebSocket connections

### Type Errors

Run type checking:

```bash
npm run type-check
```

Fix any TypeScript errors before building.

### Build Errors

Clear cache and reinstall:

```bash
rm -rf node_modules dist
npm install
npm run build
```

## Environment Variables

Create `.env.local` for local overrides:

```env
VITE_API_URL=http://localhost:8000
```

Access in code:

```typescript
const apiUrl = import.meta.env.VITE_API_URL;
```

## Browser Support

Supports modern browsers:

-   Chrome/Edge (latest)
-   Firefox (latest)
-   Safari (latest)

## Performance Optimization

### Production Build

-   Code splitting
-   Tree shaking
-   Minification
-   Asset optimization

### Runtime

-   Virtual scrolling for long message lists
-   Lazy loading for charts
-   Debounced input handling
-   Efficient WebSocket management

## Testing

### Component Testing

```bash
npm run test
```

### E2E Testing

```bash
npm run test:e2e
```

## Deployment

### Static Hosting (Vercel, Netlify)

1. Build the application:

```bash
npm run build
```

2. Deploy the `dist/` directory

3. Configure environment variables on hosting platform

### Docker

Create `Dockerfile`:

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
CMD ["npm", "run", "preview"]
```

## Next Steps

1. Ensure backend is running
2. Test chat functionality
3. Try example queries
4. Explore analytics visualizations
5. Customize styling as needed

## Resources

-   [Vue 3 Documentation](https://vuejs.org/)
-   [Vite Documentation](https://vitejs.dev/)
-   [TypeScript Documentation](https://www.typescriptlang.org/)
-   [Chart.js Documentation](https://www.chartjs.org/)
