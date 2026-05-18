import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom"; // Для навигации
import Sidebar from "../../components/Sidebar/Sidebar";

const Balance = () => {
  const [balanceHistory, setBalanceHistory] = useState([]);
  const [currentBalance, setCurrentBalance] = useState(0);
  const [isLoading, setIsLoading] = useState(true);
  const navigate = useNavigate(); // Хук для навигации

  // Тестовые данные
  const mockResponse = {
    currentBalance: 127,
    history: [
      { date: "03.32.2023", operation: "+123", balance: 123 },
      { date: "03.32.2023", operation: "+1", balance: 124 },
      { date: "03.32.2023", operation: "+1", balance: 125 },
      { date: "03.32.2023", operation: "+1", balance: 126 },
      { date: "03.32.2023", operation: "+1", balance: 127 },
    ],
  };

  // Имитация fetch запроса
  useEffect(() => {
    const fetchData = async () => {
      setIsLoading(true);

      try {
        // Здесь будет реальный запрос, когда сервер появится
        // const response = await fetch('/balance/check/', {
        //   method: 'POST',
        //   headers: { 'Content-Type': 'application/json' },
        //   body: JSON.stringify({ user_id: 'test-user-id', amount: 0 }),
        // });

        // Симуляция задержки ответа сервера
        const response = await new Promise((resolve) =>
          setTimeout(() => resolve({ json: () => mockResponse }), 1000)
        );

        const data = await response.json();

        setCurrentBalance(data.currentBalance);
        setBalanceHistory(data.history);
      } catch (error) {
        console.error("Ошибка при загрузке данных:", error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchData();
  }, []);

  const handleRechargeClick = () => {
    navigate("/recharge"); // Переход на страницу пополнения
  };

  return (
    <div style={styles.pageContainer}>
      <Sidebar />
      <div style={{ padding: "20px" }}>
        <h2>Баланс</h2>
        <h2>Текущий баланс: {isLoading ? "Загрузка..." : currentBalance}</h2>
        <h3>История баланса</h3>
        <div
          style={{
            border: "1px solid #ccc",
            borderRadius: "8px",
            padding: "10px",
            width: "150%",
          }}
        >
          <table style={{ width: "100%", borderCollapse: "collapse" }}>
            <thead>
              <tr>
                <th style={{ borderBottom: "1px solid #ccc", textAlign: "left", padding: "8px" }}>Дата</th>
                <th style={{ borderBottom: "1px solid #ccc", textAlign: "left", padding: "8px" }}>Операция</th>
                <th style={{ borderBottom: "1px solid #ccc", textAlign: "left", padding: "8px" }}>Баланс</th>
              </tr>
            </thead>
            <tbody>
              {balanceHistory.map((entry, index) => (
                <tr key={index}>
                  <td style={{ borderBottom: "1px solid #ccc", padding: "8px" }}>{entry.date}</td>
                  <td style={{ borderBottom: "1px solid #ccc", padding: "8px" }}>{entry.operation}</td>
                  <td style={{ borderBottom: "1px solid #ccc", padding: "8px" }}>{entry.balance}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <button
          onClick={handleRechargeClick}
          style={{
            marginTop: "20px",
            padding: "10px 20px",
            backgroundColor: "#007BFF",
            color: "#fff",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          Пополнить баланс
        </button>
      </div>
    </div>
  );
};

const styles = {
  pageContainer: {
    display: "flex",
    flexDirection: "row",
    fontFamily: "ManropeRegular",
  },
};

export default Balance;
