import { useEffect, useState } from "react";

import ApplicationForm from "./components/ApplicationForm";
import ResultCard from "./components/ResultCard";
import ApplicationsTable from "./components/ApplicationsTable";
import { createApplication, getApplications } from "./api/applicationsApi";
import mtuciLogo from "./assets/mtuci-logo.svg";

function App() {
  const [result, setResult] = useState(null);
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const loadApplications = async () => {
    try {
      const data = await getApplications();
      setApplications(data);
    } catch {
      setError("Не удалось загрузить историю заявок.");
    }
  };

  useEffect(() => {
    loadApplications();
  }, []);

  const handleCreateApplication = async (formData) => {
    setLoading(true);
    setError("");

    try {
      const data = await createApplication(formData);
      setResult(data);
      await loadApplications();
    } catch (err) {
      console.error(err);
      setError("Ошибка при обработке заявки. Проверьте, что backend запущен на http://localhost:8000.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <header className="top-header">
        <div className="top-header-inner">
          <div className="logo-box">
            <img src={mtuciLogo} alt="MTUCI" />
            <span>Credit Scoring</span>
          </div>

          <div className="hero-text">
            <span className="eyebrow">ML SERVICE</span>
            <h1>Система оценки кредитоспособности заёмщика</h1>
            <p>
              Расчёт вероятности дефолта на основе модели машинного обучения
              и сохранение результатов в базе данных.
            </p>
          </div>
        </div>
      </header>

      <main className="content">
        {error && <div className="error">{error}</div>}

        <ApplicationForm onSubmit={handleCreateApplication} loading={loading} />
        <ResultCard result={result} />
        <ApplicationsTable applications={applications} />
      </main>
    </div>
  );
}

export default App;
