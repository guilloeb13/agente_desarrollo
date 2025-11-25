"""
Frontend React Agent - React code review and optimization specialist
"""

import re
from typing import Any, Dict, List


class FrontendReactAgent:
    """
    Frontend React Agent

    Reviews hooks, state, props, and optimization.
    Generates corrections and tests in Jest.
    """

    def __init__(self):
        self.antipatterns = self._load_antipatterns()
        self.performance_patterns = self._load_performance_patterns()

    def _load_antipatterns(self) -> List[Dict[str, str]]:
        """Load React antipattern definitions"""
        return [
            {
                "name": "Index as Key",
                "pattern": r"\.map\s*\([^)]*,\s*index\s*\)\s*=>\s*<[^>]*key\s*=\s*\{?\s*index",
                "description": "Using index as key in lists",
                "fix": "Use unique stable IDs as keys"
            },
            {
                "name": "Inline Object Style",
                "pattern": r"style\s*=\s*\{\s*\{",
                "description": "Inline object styles cause re-renders",
                "fix": "Define styles outside component or use useMemo"
            },
            {
                "name": "Missing Dependency",
                "pattern": r"useEffect\s*\(\s*\(\s*\)\s*=>\s*\{[^}]*\}\s*,\s*\[\s*\]\s*\)",
                "description": "Empty dependency array might miss dependencies",
                "fix": "Include all dependencies used in effect"
            },
            {
                "name": "Direct State Mutation",
                "pattern": r"state\.\w+\s*=\s*|state\[\w+\]\s*=",
                "description": "Direct state mutation detected",
                "fix": "Always use setState with new object/array"
            },
            {
                "name": "Prop Drilling",
                "pattern": r"props\.\w+\.\w+\.\w+",
                "description": "Deep prop drilling detected",
                "fix": "Use Context API or state management"
            }
        ]

    def _load_performance_patterns(self) -> List[Dict[str, str]]:
        """Load performance issue patterns"""
        return [
            {
                "name": "Missing Memoization",
                "pattern": r"const\s+\w+\s*=\s*\([^)]*\)\s*=>\s*\{[^}]{200,}\}",
                "description": "Large component might need memoization",
                "fix": "Use React.memo for pure components"
            },
            {
                "name": "Expensive Computation",
                "pattern": r"\.filter\s*\([^)]+\)\s*\.map\s*\([^)]+\)",
                "description": "Expensive computation in render",
                "fix": "Use useMemo for computed values"
            },
            {
                "name": "Inline Function Prop",
                "pattern": r"onClick\s*=\s*\{\s*\(\s*\)\s*=>",
                "description": "Inline arrow function in prop",
                "fix": "Use useCallback for event handlers"
            }
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a React frontend analysis task"""
        result = {
            "agent": "frontend_react",
            "task": task_description,
            "issues": [],
            "recommendations": [],
            "risks": [],
            "patches": [],
            "test_suggestions": []
        }

        result["issues"] = self._analyze_react_issues(task_description)
        result["recommendations"] = self._generate_recommendations()
        result["test_suggestions"] = self._suggest_tests()
        result["patches"] = self._generate_patches()
        result["risks"] = self._assess_risks(result["issues"])

        return result

    def _analyze_react_issues(self, description: str) -> List[Dict[str, Any]]:
        """Analyze for React issues"""
        issues = []

        # Hooks issues
        if "hook" in description.lower() or "use" in description.lower():
            issues.extend([
                {
                    "type": "best_practice",
                    "severity": "medium",
                    "category": "hooks",
                    "message": "Verify hooks follow rules of hooks",
                    "suggestion": "Install eslint-plugin-react-hooks"
                },
                {
                    "type": "best_practice",
                    "severity": "medium",
                    "category": "custom_hooks",
                    "message": "Extract reusable logic into custom hooks",
                    "suggestion": "Create custom hooks for shared stateful logic"
                }
            ])

        # State management
        if "state" in description.lower() or "redux" in description.lower():
            issues.extend([
                {
                    "type": "architecture",
                    "severity": "medium",
                    "category": "state",
                    "message": "Evaluate state management approach",
                    "suggestion": "Use appropriate level: local, context, or global"
                },
                {
                    "type": "performance",
                    "severity": "medium",
                    "category": "rerenders",
                    "message": "Check for unnecessary re-renders",
                    "suggestion": "Use React DevTools Profiler to identify"
                }
            ])

        # Performance
        if "performance" in description.lower() or "optimiz" in description.lower():
            issues.extend([
                {
                    "type": "performance",
                    "severity": "high",
                    "category": "bundle",
                    "message": "Analyze bundle size",
                    "suggestion": "Use webpack-bundle-analyzer, implement code splitting"
                },
                {
                    "type": "performance",
                    "severity": "medium",
                    "category": "lazy_loading",
                    "message": "Implement lazy loading",
                    "suggestion": "Use React.lazy and Suspense for route-based splitting"
                }
            ])

        # General best practices
        issues.extend([
            {
                "type": "best_practice",
                "severity": "low",
                "category": "typescript",
                "message": "Use TypeScript for type safety",
                "suggestion": "Define proper types for props and state"
            },
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "accessibility",
                "message": "Check accessibility compliance",
                "suggestion": "Use eslint-plugin-jsx-a11y, test with screen readers"
            },
            {
                "type": "best_practice",
                "severity": "low",
                "category": "structure",
                "message": "Follow consistent component structure",
                "suggestion": "Use feature-based folder structure"
            }
        ])

        return issues

    def _generate_recommendations(self) -> List[str]:
        """Generate React recommendations"""
        return [
            "Use React 18+ features: Concurrent Mode, Automatic Batching",
            "Implement Error Boundaries for graceful error handling",
            "Use React Query or SWR for server state management",
            "Implement proper loading and error states",
            "Use Suspense for code splitting and data fetching",
            "Follow component composition over inheritance",
            "Use TypeScript with strict mode",
            "Implement comprehensive testing with RTL",
            "Use CSS-in-JS or CSS Modules for scoped styles",
            "Set up Storybook for component documentation"
        ]

    def _suggest_tests(self) -> List[Dict[str, Any]]:
        """Suggest tests for React components"""
        return [
            {
                "type": "unit",
                "framework": "Jest + RTL",
                "target": "Component rendering",
                "example": """
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { UserProfile } from './UserProfile';

describe('UserProfile', () => {
  const mockUser = {
    id: 1,
    name: 'John Doe',
    email: 'john@example.com'
  };

  it('renders user information', () => {
    render(<UserProfile user={mockUser} />);

    expect(screen.getByText('John Doe')).toBeInTheDocument();
    expect(screen.getByText('john@example.com')).toBeInTheDocument();
  });

  it('calls onEdit when edit button is clicked', async () => {
    const onEdit = jest.fn();
    render(<UserProfile user={mockUser} onEdit={onEdit} />);

    await userEvent.click(screen.getByRole('button', { name: /edit/i }));

    expect(onEdit).toHaveBeenCalledWith(mockUser.id);
  });

  it('shows loading state', () => {
    render(<UserProfile user={null} isLoading />);

    expect(screen.getByTestId('loading-spinner')).toBeInTheDocument();
  });
});
"""
            },
            {
                "type": "integration",
                "framework": "Jest + RTL + MSW",
                "target": "Data fetching components",
                "example": """
import { render, screen, waitFor } from '@testing-library/react';
import { rest } from 'msw';
import { setupServer } from 'msw/node';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { UserList } from './UserList';

const server = setupServer(
  rest.get('/api/users', (req, res, ctx) => {
    return res(ctx.json([
      { id: 1, name: 'User 1' },
      { id: 2, name: 'User 2' }
    ]));
  })
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('UserList', () => {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } }
  });

  const wrapper = ({ children }) => (
    <QueryClientProvider client={queryClient}>
      {children}
    </QueryClientProvider>
  );

  it('fetches and displays users', async () => {
    render(<UserList />, { wrapper });

    await waitFor(() => {
      expect(screen.getByText('User 1')).toBeInTheDocument();
      expect(screen.getByText('User 2')).toBeInTheDocument();
    });
  });

  it('shows error state on failure', async () => {
    server.use(
      rest.get('/api/users', (req, res, ctx) => {
        return res(ctx.status(500));
      })
    );

    render(<UserList />, { wrapper });

    await waitFor(() => {
      expect(screen.getByText(/error/i)).toBeInTheDocument();
    });
  });
});
"""
            },
            {
                "type": "hook",
                "framework": "React Hooks Testing Library",
                "target": "Custom hooks",
                "example": """
import { renderHook, act } from '@testing-library/react';
import { useCounter } from './useCounter';

describe('useCounter', () => {
  it('initializes with default value', () => {
    const { result } = renderHook(() => useCounter());
    expect(result.current.count).toBe(0);
  });

  it('initializes with provided value', () => {
    const { result } = renderHook(() => useCounter(10));
    expect(result.current.count).toBe(10);
  });

  it('increments counter', () => {
    const { result } = renderHook(() => useCounter());

    act(() => {
      result.current.increment();
    });

    expect(result.current.count).toBe(1);
  });

  it('decrements counter', () => {
    const { result } = renderHook(() => useCounter(5));

    act(() => {
      result.current.decrement();
    });

    expect(result.current.count).toBe(4);
  });
});
"""
            }
        ]

    def _generate_patches(self) -> List[Dict[str, str]]:
        """Generate React code patches"""
        return [
            {
                "description": "Optimize component with useMemo and useCallback",
                "before": """
const UserList = ({ users, onSelect }) => {
  const sortedUsers = users.filter(u => u.active).sort((a, b) =>
    a.name.localeCompare(b.name)
  );

  return (
    <ul>
      {sortedUsers.map((user, index) => (
        <li key={index} onClick={() => onSelect(user.id)}>
          {user.name}
        </li>
      ))}
    </ul>
  );
};
""",
                "after": """
const UserList = React.memo(({ users, onSelect }) => {
  const sortedUsers = useMemo(
    () => users
      .filter(u => u.active)
      .sort((a, b) => a.name.localeCompare(b.name)),
    [users]
  );

  const handleSelect = useCallback(
    (userId) => onSelect(userId),
    [onSelect]
  );

  return (
    <ul>
      {sortedUsers.map((user) => (
        <li key={user.id} onClick={() => handleSelect(user.id)}>
          {user.name}
        </li>
      ))}
    </ul>
  );
});
"""
            },
            {
                "description": "Implement proper error boundary",
                "before": """
// No error handling
const App = () => (
  <div>
    <UserProfile />
  </div>
);
""",
                "after": """
class ErrorBoundary extends React.Component {
  state = { hasError: false, error: null };

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    console.error('Error caught:', error, errorInfo);
    // Send to error tracking service
  }

  render() {
    if (this.state.hasError) {
      return (
        <div role="alert">
          <h2>Something went wrong</h2>
          <button onClick={() => this.setState({ hasError: false })}>
            Try again
          </button>
        </div>
      );
    }
    return this.props.children;
  }
}

const App = () => (
  <ErrorBoundary>
    <div>
      <UserProfile />
    </div>
  </ErrorBoundary>
);
"""
            },
            {
                "description": "Implement code splitting with lazy loading",
                "before": """
import { Dashboard } from './pages/Dashboard';
import { Settings } from './pages/Settings';
import { Reports } from './pages/Reports';

const App = () => (
  <Routes>
    <Route path="/dashboard" element={<Dashboard />} />
    <Route path="/settings" element={<Settings />} />
    <Route path="/reports" element={<Reports />} />
  </Routes>
);
""",
                "after": """
import { lazy, Suspense } from 'react';

const Dashboard = lazy(() => import('./pages/Dashboard'));
const Settings = lazy(() => import('./pages/Settings'));
const Reports = lazy(() => import('./pages/Reports'));

const PageLoader = () => (
  <div className="page-loader">Loading...</div>
);

const App = () => (
  <Suspense fallback={<PageLoader />}>
    <Routes>
      <Route path="/dashboard" element={<Dashboard />} />
      <Route path="/settings" element={<Settings />} />
      <Route path="/reports" element={<Reports />} />
    </Routes>
  </Suspense>
);
"""
            }
        ]

    def _assess_risks(self, issues: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Assess frontend risks"""
        risks = []

        performance_issues = [i for i in issues if i.get("type") == "performance"]
        if performance_issues:
            risks.append({
                "risk": f"{len(performance_issues)} performance issues detected",
                "impact": "Poor user experience, high bounce rate",
                "severity": "high",
                "mitigation": "Profile and optimize rendering performance"
            })

        accessibility_issues = [i for i in issues if i.get("category") == "accessibility"]
        if accessibility_issues:
            risks.append({
                "risk": "Accessibility compliance issues",
                "impact": "Legal risk, excluded users",
                "severity": "medium",
                "mitigation": "Conduct accessibility audit"
            })

        return risks

    def analyze_code(self, code: str) -> List[Dict[str, Any]]:
        """Analyze actual React code"""
        issues = []

        for pattern in self.antipatterns:
            if re.search(pattern["pattern"], code):
                issues.append({
                    "type": "antipattern",
                    "severity": "medium",
                    "name": pattern["name"],
                    "message": pattern["description"],
                    "suggestion": pattern["fix"]
                })

        for pattern in self.performance_patterns:
            if re.search(pattern["pattern"], code):
                issues.append({
                    "type": "performance",
                    "severity": "medium",
                    "name": pattern["name"],
                    "message": pattern["description"],
                    "suggestion": pattern["fix"]
                })

        return issues
