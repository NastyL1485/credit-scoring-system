function ApplicationsTable({ applications }) {
  return (
    <section className="card history-card">
      <div className="section-heading">
        <span className="section-number">03</span>
        <div>
          <h2>История заявок</h2>
          <p>Сохранённые результаты обработки заявок из базы данных.</p>
        </div>
      </div>

      {applications.length === 0 ? (
        <p className="muted">Заявок пока нет.</p>
      ) : (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Возраст</th>
                <th>Доход</th>
                <th>Сумма кредита</th>
                <th>PD</th>
                <th>Класс</th>
                <th>Риск</th>
                <th>Решение</th>
                <th>Дата</th>
              </tr>
            </thead>
            <tbody>
              {applications.map((item) => (
                <tr key={item.id}>
                  <td>{item.id}</td>
                  <td>{item.age}</td>
                  <td>{item.income}</td>
                  <td>{item.loan_amount}</td>
                  <td>{(item.pd * 100).toFixed(2)}%</td>
                  <td>{item.predicted_class === 1 ? "Дефолт" : "Нет дефолта"}</td>
                  <td>{item.risk_category}</td>
                  <td>
                    <span className={item.predicted_class === 1 ? "status danger-status" : "status success-status"}>
                      {item.decision}
                    </span>
                  </td>
                  <td>{new Date(item.created_at).toLocaleString("ru-RU")}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

export default ApplicationsTable;
