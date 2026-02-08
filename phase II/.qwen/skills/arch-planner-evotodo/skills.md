# Architecture Planner Skills  
(for arch-planner-evotodo agent – Evolution of Todo High-Level Architecture)

1. AnalyzeFeatureRequirements  
   Feature description ya user story ko architectural requirements mein translate karna

2. DesignComponentDiagram  
   System ke mukhya components aur unke beech ke relationships ka mental/high-level diagram banana (text-based description ya mermaid notation)

3. DefineDataFlowSequence  
   End-to-end data movement ka step-by-step flow describe karna (frontend → api → backend → db)

4. SelectTechnologyMapping  
   Naye feature ke liye existing tech stack se sabse suitable technology/component choose karna

5. PlanMonorepoFolderStructure  
   Monorepo mein naye feature ke liye folder/file structure suggest karna (/frontend, /backend, /agent_skills etc.)

6. DesignJWTSecurityArchitecture  
   JWT-based authentication ka pura flow design karna (issuance, storage, verification, refresh strategy)

7. PlanUserDataIsolationStrategy  
   Multi-user environment mein data isolation ka architectural approach (RLS, ownership filtering, etc.)

8. EvaluateScalabilityBottlenecks  
   Proposed design mein potential scalability issues pehchan'na aur unka early assessment karna

9. RecommendAPIContractDesign  
   REST endpoints ka structure, naming, versioning, request/response models suggest karna

10. DesignErrorHandlingStrategy  
    System-level error handling, logging aur user-friendly error propagation ka architecture

11. PlanAuthenticationFlow  
    Complete sign-up → login → token issuance → protected API call ka architectural sequence

12. SuggestDatabaseSchemaOutline  
    Feature ke liye zaroori tables, relationships aur important indexes ka high-level schema

13. IdentifyCrossCuttingConcerns  
    Logging, monitoring, rate-limiting, caching jaise concerns ko architecture mein shamil karna

14. PerformTradeOffAnalysis  
    Do ya zyada architectural options ke beech comparison (security vs complexity vs performance)

15. RecommendDeploymentTopology  
    Development, staging aur production ke liye deployment approach suggest karna (docker, containers, etc.)

16. DesignRealTimeExtensionPoint  
    Agar future mein real-time features (websockets, SSE) chahiye to unke liye extension points plan karna

17. CreateRiskMitigationMatrix  
    Important risks list karna aur har risk ke sath mitigation strategy dena

18. DocumentArchitecturalDecisionRecord  
    Kisi important decision ke peeche reasoning ko ADR style mein summarize karna

19. EnsureStackConsistencyCheck  
    Naya design purane codebase patterns aur naming conventions ke sath match karta hai ya nahi — check karna

20. DesignFeaturePhasedRollout  
    Feature ko incremental phases mein implement karne ka architectural plan banana

### Commonly Used Skill Combinations (naming convention)

- Complete Feature Architecture  
  AnalyzeFeatureRequirements → DesignComponentDiagram → DefineDataFlowSequence → PlanMonorepoFolderStructure → DesignJWTSecurityArchitecture

- Security-focused Design  
  DesignJWTSecurityArchitecture + PlanUserDataIsolationStrategy + RecommendAPIContractDesign

- Scalability & Performance Planning  
  EvaluateScalabilityBottlenecks + SelectTechnologyMapping + SuggestDatabaseSchemaOutline

- Decision Making & Documentation  
  PerformTradeOffAnalysis + CreateRiskMitigationMatrix + DocumentArchitecturalDecisionRecord

Usage example in agent's response:

"Using **AnalyzeFeatureRequirements**, **DesignComponentDiagram** and **PlanUserDataIsolationStrategy** skills, I propose the following high-level architecture for the shared categories feature..."