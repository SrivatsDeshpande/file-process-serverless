import { Route, Routes, NavLink } from "react-router-dom";
import JobStatusPage from "./components/JobStatusPage";
import ResultsPage from "./components/ResultsPage";
import UploadPage from "./components/UploadPage";

function App() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b bg-white/90 backdrop-blur sticky top-0 z-20">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
          <div>
            <h1 className="text-xl font-semibold">File Processing Dashboard</h1>
            <p className="text-sm text-slate-500">Upload CSV jobs, watch processing, and review results.</p>
          </div>
          <nav className="flex gap-4">
            <NavLink className={({ isActive }) => isActive ? "text-slate-900 font-semibold" : "text-slate-500 hover:text-slate-900"} to="/">Upload</NavLink>
            <NavLink className={({ isActive }) => isActive ? "text-slate-900 font-semibold" : "text-slate-500 hover:text-slate-900"} to="/status">Status</NavLink>
            <NavLink className={({ isActive }) => isActive ? "text-slate-900 font-semibold" : "text-slate-500 hover:text-slate-900"} to="/results">Results</NavLink>
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-6xl p-6">
        <Routes>
          <Route path="/" element={<UploadPage />} />
          <Route path="/status" element={<JobStatusPage />} />
          <Route path="/results" element={<ResultsPage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
