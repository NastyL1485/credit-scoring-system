function ResultCard({ result }) {
  if (!result) {
    return (
      <section className="card result-card empty-result">
        <div className="section-heading">
          <span className="section-number">02</span>
          <div>
            <h2>Результат оценки</h2>
            <p>После отправки заявки здесь появится рассчитанная вероятность дефолта.</p>
          </div>
        </div>
      </section>
    );
  }

  const pdPercent = (result.pd * 100).toFixed(2);
  const thresholdPercent = (result.threshold * 100).toFixed(2);
  const isDefault = result.predicted_class === 1;

  return (
    <section className={`card result-card ${isDefault ? "danger" : "success"}`}>
      <div className="section-heading">
        <span className="section-number">02</span>
        <div>
          <h2>Результат оценки</h2>
          <p>Итог работы ML-модуля и выбранного порога классификации.</p>
        </div>
      </div>

      <div className="pd-block">
        <span>Probability of Default</span>
        <strong>{pdPercent}%</strong>
      </div>

      <div className="result-grid">
        <div>
          <span>Порог</span>
          <strong>{thresholdPercent}%</strong>
        </div>

        <div>
          <span>Класс</span>
          <strong>{isDefault ? "Дефолт" : "Нет дефолта"}</strong>
        </div>

        <div>
          <span>Категория риска</span>
          <strong>{result.risk_category}</strong>
        </div>

        <div>
          <span>Решение</span>
          <strong>{result.decision}</strong>
        </div>
      </div>
    </section>
  );
}

export default ResultCard;
