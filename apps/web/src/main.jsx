import "./lib/pwa";
import { applyPrefs } from "./lib/prefs";
applyPrefs();
import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AuthProvider, useAuth } from "./lib/auth";
import { I18nProvider } from "./lib/i18n";
import Dashboard from "./pages/Dashboard";
import Placement from "./pages/Placement";
import Layout from "./components/Layout";
import Auth from "./pages/Auth";
import Settings from "./pages/Settings";
import { Help, Docs } from "./pages/HelpDocs";
import Admin from "./pages/Admin";
import Onboarding from "./pages/Onboarding";
import ResetPassword from "./pages/ResetPassword";
import Vocabulary from "./pages/Vocabulary";
import DailyEnglish from "./pages/DailyEnglish";
import SatDaily from "./pages/SatDaily";
import MsmDaily from "./pages/MsmDaily";
import { TopicsList, TopicPage } from "./pages/Topics";
import { useWorkspace } from "./lib/workspace";
function DailyRoute() { const ws = useWorkspace(); return ws === "sat" ? <SatDaily /> : ws === "msmath" ? <MsmDaily /> : <DailyEnglish />; }
import Lesson from "./pages/Lesson";
import { Explore, ExploreFeature, FullMock } from "./pages/Simple";
import { MsmMockPlayer, MsmMockReview } from "./pages/MsmMock";
import { MsoMockPlayer, MsoMockReview } from "./pages/MsoMock";
import ProfilePage, { MyProfile } from "./pages/ProfilePage";
import { ShadowPlayer } from "./pages/Shadowing";
import SectionPractice, { PracticeTest } from "./pages/SectionPractice";
import "./styles.css";
import "./theme-dark.css";
import { applyTheme } from "./lib/theme";

applyTheme();

// Kirmagan → /auth; maqsad tanlamagan → /onboarding
function Protected({ children, allowNotOnboarded = false, allowNoPlacement = false }) {
  const { session, profile, loading } = useAuth();
  if (loading || (session && !profile)) return <div className="loader full" />;
  if (!session) return <Navigate to="/auth" replace />;
  if ((!profile.onboarded || !profile.username) && !allowNotOnboarded) return <Navigate to="/onboarding" replace />;
  // Kirish testi ingliz tili uchun; rus va koreys tili kursida kerak emas
  const noPlacementWs = (profile.workspace || "").startsWith("lang-") && profile.workspace !== "lang-en";
  if (profile.onboarded && profile.username && !profile.placement_done_at && !allowNoPlacement && !allowNotOnboarded && !noPlacementWs) return <Navigate to="/placement" replace />;
  return children;
}

function App() {
  return (
    <Routes>
      <Route path="/auth" element={<Auth />} />
      <Route path="/reset-password" element={<ResetPassword />} />
      <Route path="/onboarding" element={<Protected allowNotOnboarded><Onboarding /></Protected>} />
      <Route path="/placement" element={<Protected allowNoPlacement><Placement /></Protected>} />
      <Route path="/daily/lesson/:id" element={<Protected><Lesson /></Protected>} />
      <Route path="/daily/unit/:id/:kind" element={<Protected><Lesson /></Protected>} />
      <Route path="/mock/msm/:n" element={<Protected><MsmMockPlayer /></Protected>} />
      <Route path="/mock/mso/:n" element={<Protected><MsoMockPlayer /></Protected>} />
      <Route element={<Protected><Layout /></Protected>}>
        <Route index element={<Navigate to="/dashboard" replace />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/daily" element={<DailyRoute />} />
        <Route path="/vocab" element={<Vocabulary />} />
        <Route path="/topics" element={<TopicsList />} />
        <Route path="/topics/:code" element={<TopicPage />} />
        <Route path="/practice" element={<SectionPractice />} />
        <Route path="/practice/:id" element={<PracticeTest />} />
        <Route path="/mock" element={<FullMock />} />
        <Route path="/mock/msm/r/:id" element={<MsmMockReview />} />
        <Route path="/mock/mso/r/:id" element={<MsoMockReview />} />
        <Route path="/explore" element={<Explore />} />
        <Route path="/explore/:slug" element={<ExploreFeature />} />
        <Route path="/profile" element={<MyProfile />} />
        <Route path="/settings" element={<Settings />} />
        <Route path="/help" element={<Help />} />
        <Route path="/docs" element={<Docs />} />
        <Route path="/admin" element={<Admin />} />
        <Route path="/u/:username" element={<ProfilePage />} />
        <Route path="/shadowing/v/:id" element={<ShadowPlayer />} />
        <Route path="/shadowing/:id" element={<ShadowPlayer />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <BrowserRouter>
      <I18nProvider>
        <AuthProvider>
          <App />
        </AuthProvider>
      </I18nProvider>
    </BrowserRouter>
  </React.StrictMode>,
);

// PWA: ilovani o'rnatish imkoniyati uchun service worker (faqat production'da)
if (import.meta.env.PROD && "serviceWorker" in navigator) {
  window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {}));
}
