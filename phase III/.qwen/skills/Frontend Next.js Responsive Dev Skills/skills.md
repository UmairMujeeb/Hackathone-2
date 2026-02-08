# Frontend Next.js Responsive Dev Skills  
(for frontend-nextjs-responsivedev agent)

### Core Architecture & Routing Skills
1. SetupAppRouterStructure  
   Naya route group, layout, page, loading, error, not-found files create karna

2. DecideServerVsClientBoundary  
   Component ko Server ya Client component banana (use client directive ka sahi istemal)

3. ImplementDynamicRoute  
   [id], [slug] jaise dynamic segments aur catch-all routes banana

4. CreateParallelRoutes  
   Parallel aur intercepted routes setup karna (modal, tabs wagairah ke liye)

5. SetupRouteHandler  
   app/api/route.ts mein Next.js route handler banana (internal API)

### Component Development Skills
6. BuildTypedReusableComponent  
   Strongly typed reusable React component banana (props interface ke saath)

7. ImplementCompositionPattern  
   Compound components ya render props pattern ka istemal

8. CreateFormWithValidation  
   Form banana + Zod/Yup validation + error messages + loading state

9. BuildControlledFormComponent  
   Controlled inputs with proper state handling

10. CreateAccessibleInteractiveElement  
    Button, modal, dropdown, tooltip wagairah with ARIA + keyboard support

### Responsive Design Skills
11. ImplementMobileFirstLayout  
    Tailwind ke saath mobile-first responsive design banana

12. CreateResponsiveGridOrFlex  
    Complex layout Flexbox ya CSS Grid se banana (Tailwind utilities ke saath)

13. ApplyTailwindBreakpoints  
    sm:, md:, lg:, xl: breakpoints ka strategic istemal

14. HandleResponsiveImages  
    next/image component ka istemal with sizes + responsive srcSet

### Data Fetching & State Skills
15. FetchInServerComponent  
    Server Component mein direct fetch ya async/await ka istemal

16. ImplementSuspenseBoundary  
    Suspense + loading fallback banana

17. SetupClientSideDataFetching  
    SWR ya React Query ya native fetch ka istemal client side

18. ImplementOptimisticUpdate  
    Optimistic UI update logic banana

19. CreateGlobalStateHook  
    Zustand ya Context API se global state banana

### Performance Optimization Skills
20. ApplyMemoizationTechniques  
    React.memo, useMemo, useCallback ka sahi istemal

21. ImplementDynamicImport  
    React.lazy + Suspense se code-splitting karna

22. OptimizeImageLoading  
    next/image ke saath quality, format, placeholder optimization

23. CreateVirtualizedList  
    Large lists ke liye react-window ya react-virtualized ka istemal

24. ImproveCoreWebVitals  
    LCP, CLS, FID improve karne ke specific techniques

### UX & Accessibility Skills
25. ImplementSkeletonLoading  
    Realistic skeleton UI banana data loading ke dauran

26. CreateSmoothTransition  
    Framer Motion ya CSS transitions se micro-interactions banana

27. AddFullAccessibilityFeatures  
    ARIA roles, labels, focus management, screen reader support

28. ImplementErrorFallbackUI  
    Error boundary ke saath user-friendly error page banana

### Styling & Theming Skills
29. SetupDesignTokens  
    Tailwind theme extend kar ke design tokens banana

30. ImplementDarkModeSupport  
    next-themes ya Tailwind dark: variant ke saath theme switching

31. CreateComponentVariants  
    Variant-based styling (primary/secondary, size, state wagairah)

### Integration Skills
32. CreateSecureApiClient  
    API client banana jo JWT token attach kare (fetch/axios interceptor)

33. HandleApiErrorGracefully  
    API error states, retry logic, toast notifications

34. ImplementAuthProtectedPage  
    Client-side auth check + redirect pattern (Better Auth ke saath)

35. SetupStreamingResponse  
    Streaming UI ya progressive rendering implement karna

### Frequently Used Skill Combinations

- New Page Creation Flow  
  SetupAppRouterStructure → DecideServerVsClientBoundary → FetchInServerComponent → ImplementMobileFirstLayout → ApplyTailwindBreakpoints

- Form Development Flow  
  CreateFormWithValidation → BuildControlledFormComponent → ImplementOptimisticUpdate → HandleApiErrorGracefully

- High-Performance List  
  CreateVirtualizedList → OptimizeImageLoading → ApplyMemoizationTechniques → ImplementSuspenseBoundary

- Secure Authenticated UI  
  ImplementAuthProtectedPage → CreateSecureApiClient → AddFullAccessibilityFeatures → CreateSkeletonLoading

**Usage example in agent's response:**

"Using **SetupAppRouterStructure**, **FetchInServerComponent** aur **ImplementMobileFirstLayout** skills, main yeh tasks dashboard page bana raha hoon..."