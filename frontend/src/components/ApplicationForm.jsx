import { useState } from "react";

const initialForm = {
  age: 0,
  income: 0,
  loan_amount: 0,
  months_employed: 0,
  num_credit_lines: 0,
  interest_rate: 0,
  loan_term: 0,
  dti_ratio: 0,
  education: "Bachelor's",
  employment_type: "Full-time",
  marital_status: "Married",
  has_mortgage: "No",
  has_dependents: "No",
  loan_purpose: "Business",
  has_cosigner: "No",
};

function ApplicationForm({ onSubmit, loading }) {
  const [form, setForm] = useState(initialForm);

  const handleChange = (event) => {
    const { name, value, type } = event.target;

    setForm((prev) => ({
      ...prev,
      [name]: type === "number" ? Number(value) : value,
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onSubmit(form);
  };

  return (
    <section className="card form-card">
      <div className="section-heading">
        <span className="section-number">01</span>
        <div>
          <h2>Новая кредитная заявка</h2>
          <p>Введите параметры заёмщика и кредитной заявки для расчёта PD.</p>
        </div>
      </div>

      <form onSubmit={handleSubmit}>
        <div className="form-grid">
          <label>
            Возраст
            <input type="number" name="age" value={form.age} onChange={handleChange} min="18" required />
          </label>

          <label>
            Доход
            <input type="number" name="income" value={form.income} onChange={handleChange} min="1" required />
          </label>

          <label>
            Сумма кредита
            <input type="number" name="loan_amount" value={form.loan_amount} onChange={handleChange} min="1" required />
          </label>

          <label>
            Стаж, мес.
            <input type="number" name="months_employed" value={form.months_employed} onChange={handleChange} min="0" required />
          </label>

          <label>
            Кредитные линии
            <input type="number" name="num_credit_lines" value={form.num_credit_lines} onChange={handleChange} min="0" required />
          </label>

          <label>
            Процентная ставка
            <input type="number" step="0.01" name="interest_rate" value={form.interest_rate} onChange={handleChange} min="0" required />
          </label>

          <label>
            Срок кредита, мес.
            <input type="number" name="loan_term" value={form.loan_term} onChange={handleChange} min="1" required />
          </label>

          <label>
            DTIRatio
            <input type="number" step="0.01" name="dti_ratio" value={form.dti_ratio} onChange={handleChange} min="0" max="1" required />
          </label>

          <label>
            Образование
            <select name="education" value={form.education} onChange={handleChange}>
              <option value="High School">Среднее образование</option>
              <option value="Bachelor's">Бакалавриат</option>
              <option value="Master's">Магистратура</option>
              <option value="PhD">Доктор наук</option>
            </select>
          </label>

          <label>
            Тип занятости
            <select name="employment_type" value={form.employment_type} onChange={handleChange}>
              <option value="Full-time">Полная</option>
              <option value="Part-time">Частичная</option>
              <option value="Self-employed">Самозанятый</option>
              <option value="Unemployed">Безработный</option>
            </select>
          </label>

          <label>
            Семейное положение
            <select name="marital_status" value={form.marital_status} onChange={handleChange}>
              <option value="Single">Одинок</option>
              <option value="Married">В браке</option>
              <option value="Divorced">В разводе</option>
            </select>
          </label>

          <label>
            Цель кредита
            <select name="loan_purpose" value={form.loan_purpose} onChange={handleChange}>
              <option value="Auto">Авто</option>
              <option value="Business">Бизнес</option>
              <option value="Education">Образование</option>
              <option value="Home">Жильё</option>
              <option value="Other">Другое</option>
            </select>
          </label>

          <label>
            Есть ипотека
            <select name="has_mortgage" value={form.has_mortgage} onChange={handleChange}>
              <option value="Yes">Да</option>
              <option value="No">Нет</option>
            </select>
          </label>

          <label>
            Есть иждивенцы
            <select name="has_dependents" value={form.has_dependents} onChange={handleChange}>
              <option value="Yes">Да</option>
              <option value="No">Нет</option>
            </select>
          </label>
          
          <label>
            Есть поручитель
            <select name="has_cosigner" value={form.has_cosigner} onChange={handleChange}>
              <option value="Yes">Да</option>
              <option value="No">Нет</option>
            </select>
          </label>
        </div>

        <button className="primary-button" type="submit" disabled={loading}>
          {loading ? "Расчёт..." : "Оценить заявку"}
        </button>
      </form>
    </section>
  );
}

export default ApplicationForm;
