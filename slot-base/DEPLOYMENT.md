# Deployment Guide for Stake Engine

## Overview

This guide covers deploying the base slot game to stake.com using Stake Engine.

## Prerequisites

1. Stake Engine account (https://engine.stake.com/)
2. Completed game build
3. RGS backend deployment
4. Math SDK generated books

## Deployment Steps

### Step 1: Build the Frontend

```bash
cd slot-base
npm install
npm run build
```

Output should be in `dist/` directory:

```
dist/
├── index.html
├── _app/
│   └── immutable/
│       ├── chunks/
│       ├── components/
│       └── entry/
├── assets/
└── favicon.svg
```

### Step 2: Prepare for Upload

Create a deployment folder:

```bash
mkdir deployment
cp -r dist/* deployment/
```

Ensure folder structure:

```
deployment/
├── index.html
├── _app/
├── assets/
└── favicon.svg
```

### Step 3: Upload to Stake Engine

1. Login to https://engine.stake.com/
2. Navigate to your game
3. Go to **Files** page
4. Click **Import Files**
5. Select the entire `deployment/` folder
6. Wait for upload to complete

### Step 4: Publish Frontend

1. After upload completes
2. Click **Publish Game**
3. Select **Front End**
4. Choose environment (staging/production)
5. Confirm publication

### Step 5: Test Game Session

1. Go to **Developer** page
2. Click **Start Game Session**
3. Click **Launch in New Tab**
4. Test game functionality:
   - Authenticate properly
   - Balance displays correctly
   - Spin works
   - Wins calculate correctly
   - Balance updates after spin

### Step 6: Get Query String Parameters

From the launched game URL, extract query parameters:

```
https://your-game.stake.com/?
  token=abc123
  currency=USD
  jurisdiction=US
  social=false
```

### Step 7: Configure Backend RGS

Update `rgsClient.ts` with real API endpoints:

```typescript
export class RGSClient {
  private apiUrl = "https://rgs-api.stake.com";

  async authenticate(): Promise<AuthenticateResponse> {
    const response = await fetch(`${this.apiUrl}/authenticate`, {
      method: "POST",
      body: JSON.stringify({ token: this.token }),
    });
    return response.json();
  }

  async play(amount: number): Promise<PlayResponse> {
    const response = await fetch(`${this.apiUrl}/play`, {
      method: "POST",
      body: JSON.stringify({
        amount,
        sessionId: this.sessionId,
      }),
    });
    return response.json();
  }
}
```

### Step 8: Deploy Backend

#### Option A: Stake Engine Hosting

If using Stake Engine's RGS hosting:

1. Upload Math SDK generated files
2. Configure game rules
3. Set RTP percentage
4. Deploy backend

#### Option B: Custom Backend

If hosting your own backend:

1. Deploy RGS server
2. Configure database
3. Set up session management
4. Enable CORS for frontend domain

### Step 9: Test Complete Flow

Test with Stake Engine test environment:

1. Place bets with test currency
2. Verify spins complete
3. Check win calculations
4. Monitor balance updates
5. Test edge cases (max bet, minimum bet, zero balance)

### Step 10: Go Live

1. Backend verified working
2. All tests passing
3. Game published to production
4. Monitoring enabled

## Environment Configuration

### Development

```bash
npm run dev
# Local testing at http://localhost:5173
# Uses mock RGS client
```

### Staging

```bash
npm run build
# Deploy to Stake Engine staging environment
# Uses staging RGS API
```

### Production

```bash
npm run build
# Deploy to Stake Engine production
# Uses production RGS API
# Full monitoring and analytics
```

## Performance Optimization for Production

### 1. Enable Gzip Compression

```bash
# In vite.config.ts
import compression from 'vite-plugin-compression';

export default {
  plugins: [
    compression({
      algorithm: 'gzip',
      ext: '.js.gz',
    }),
  ],
};
```

### 2. Enable Code Splitting

```typescript
// vite.config.ts
export default defineConfig({
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ["svelte", "pixi.js"],
        },
      },
    },
  },
});
```

### 3. Optimize Assets

```bash
# Compress images
npx imagemin dist/assets/* --out-dir=dist/assets

# Minify CSS/JS (Vite does this by default in production)
```

### 4. Cache Strategy

```typescript
// In production server headers
Cache-Control: max-age=31536000 for /assets/*
Cache-Control: no-cache for /index.html
```

## Monitoring & Analytics

### Add Error Logging

```typescript
// In Game.svelte
const logError = (error: Error, context: string) => {
  if (window.sentryClient) {
    window.sentryClient.captureException(error, {
      contexts: { game: context },
    });
  }
};
```

### Track Game Metrics

```typescript
const trackMetrics = () => {
  eventEmitter.subscribe("spinComplete", () => {
    console.log("Spin metrics:", {
      balance: gameState.balance,
      bet: gameState.bet,
      win: gameState.totalWin,
      timestamp: new Date().toISOString(),
    });
  });
};
```

## Troubleshooting

### Issue: Blank Screen After Upload

**Solution**:

- Check browser console for errors
- Verify index.html is in root
- Check asset paths (\_app/, assets/)

### Issue: 404 Errors on Assets

**Solution**:

- Ensure build output includes all folders
- Check public URL configuration
- Verify case sensitivity in file names

### Issue: Balance Not Updating

**Solution**:

- Check RGS API response format
- Verify session token is valid
- Check for CORS errors

### Issue: Slow Load Times

**Solution**:

- Enable gzip compression
- Optimize assets
- Check network tab for large files
- Consider code splitting

### Issue: Authentication Fails

**Solution**:

- Verify query string parameters are present
- Check token validity
- Verify jurisdiction matches
- Check CORS headers

## Rollback Procedure

If game has issues in production:

1. Keep previous version backed up
2. Revert to previous version in Stake Engine
3. Investigate issue locally
4. Fix and rebuild
5. Test thoroughly in staging
6. Deploy fixed version

## Maintenance

### Regular Updates

- Security patches
- Bug fixes
- Feature additions
- Performance improvements

### Version Control

```bash
git tag v1.0.0
git tag v1.1.0 (after update)
```

### Update Process

1. Fix issues locally
2. Test thoroughly
3. Build new version
4. Deploy to staging
5. Test in staging
6. Deploy to production

## Support

For Stake Engine specific issues:

- Documentation: https://stake-engine.com/docs/
- Contact: support@stake-engine.com
- Forum: https://community.stake-engine.com/

## Security Checklist

- [ ] No hardcoded credentials in code
- [ ] Use environment variables for API keys
- [ ] Validate all user input
- [ ] Sanitize API responses
- [ ] Enable HTTPS
- [ ] Set proper CORS headers
- [ ] Use secure RNG for randomization
- [ ] Implement rate limiting
- [ ] Add fraud detection
- [ ] Log all transactions

## Next Steps After Deployment

1. Monitor player activity
2. Collect feedback from players
3. Monitor for bugs/crashes
4. Track game statistics
5. Plan feature updates
6. Optimize based on player behavior

## Additional Resources

- Web SDK: ../README.md
- Math SDK: ../README (1).md
- RGS SDK: ../README (2).md
- Stake Engine Docs: https://engine.stake.com/docs/
