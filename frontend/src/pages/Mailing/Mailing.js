import React, { useState, useEffect } from "react";
import Sidebar from "../../components/Sidebar/Sidebar";
import API_BASE_URL from "../../config";
import { useLocation } from "react-router-dom";
import axios from "axios";

const Mailing = () => {
  const location = useLocation();
  const { state } = location;
  const [vacancy, setVacancy] = useState("");

  const [vacancies, setVacancies] = useState([]);
  const initialVacancy = state?.selectedVacancy || "";

  const [selectedVacancy, setSelectedVacancy] = useState(initialVacancy);
  const [userLinks, setUserLinks] = useState("");
  const [userBotTocen, setUserBotTocen] = useState("");
  const [questionsUser, setQuestionsUser] = useState("");
  const [description, setDescription] = useState("");
  const [cost, setCost] = useState(0);
  const [status, setStatus] = useState("");
  const [balance, setBalance] = useState(100); // Пример начального баланса

  useEffect(() => {
    const fetchVacancies = async () => {
      const token = localStorage.getItem("access_token");

      try {
        const results = await Promise.allSettled([
          axios.get(`${API_BASE_URL}/vacancy/get_vacancies/`, {
            headers: { Authorization: `Bearer ${token}` },
          }),
          axios.get(`${API_BASE_URL}/vacancy/get_user_vacancies/`, {
            headers: { Authorization: `Bearer ${token}` },
          }),
        ]);

        let allVacancies = [];
        results.forEach((result) => {
          if (result.status === "fulfilled" && result.value.status === 200) {
            allVacancies.push(...result.value.data.vacancies);
          } else {
            console.error("Ошибка при получении вакансий:", result.reason);
          }
        });

        setVacancies(allVacancies);
      } catch (error) {
        console.error("Ошибка при загрузке вакансий:", error);
      }
    };

    fetchVacancies();
  }, []);
  const handleUserLinksChange = (e) => {
    const input = e.target.value;
  
    // Разделяем текст по пробелам и добавляем "t.me/" к именам без него
    const updatedLinks = input
      .split(/\s+/)
      .map((link) => {
        if (link.trim() === "") return ""; // Пропуск пустых строк
        if (!link.startsWith("t.me/")) {
          return `t.me/${link}`;
        }
        return link;
      })
      .join(" ");
  
    setUserLinks(updatedLinks);
  };
  
  const handleKeyDown = (e) => {
    if (e.key === "Backspace") {
      // При нажатии Backspace проверяем, если удаляется только "t.me/" перед именем
      const cursorPosition = e.target.selectionStart;
      const textBeforeCursor = userLinks.slice(0, cursorPosition);
  
      if (textBeforeCursor.endsWith("t.me/")) {
        // Удаляем "t.me/" перед именем
        const updatedText = userLinks.slice(0, cursorPosition - 5) + userLinks.slice(cursorPosition);
        setUserLinks(updatedText);
        e.preventDefault(); // Предотвращаем стандартное удаление символа
      }
    }
  };
  
  const handleCalculateCost = () => {
    const users = userLinks.trim().split(/\s+/);
    setCost(users.length * 5);
  };

  const handleSubmit = async () => {
    const token = localStorage.getItem("access_token");
  
    // Проверка заполнения всех полей
    if (!selectedVacancy) {
      setStatus("Пожалуйста, выберите вакансию.");
      return;
    }

    // Проверка заполнения всех полей
    if (!userLinks || !description || !userBotTocen || !questionsUser) {
      setStatus("Заполните все поля.");
      return;
    }
  
    // Проверка валидности токена Telegram бота
    const botTokenRegex = /^[0-9]{10}:[A-Za-z0-9_-]{35}$/;
    if (!botTokenRegex.test(userBotTocen)) {
      setStatus("Неверный формат токена бота Telegram.");
      return;
    }
  
    // Проверка валидности ссылок Telegram пользователей
    const userLinksArray = userLinks.trim().split(/\s+/);
  
    // Проверка баланса
    if (cost > balance) {
      setStatus("Недостаточно средств, пополните баланс в разделе Баланс.");
      return;
    }
  
    setStatus("Рассылка выполняется...");
  
    const questionsArray = questionsUser
      .split("\n")
      .map((q) => q.trim())
      .filter((q) => q !== "");
  
    try {
      const response = await fetch(`${API_BASE_URL}/mailing/send`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          vacancy_type: Number(vacancy),
          mail_message: description,
          tg_user_links: userLinksArray,
          tg_bot_token: userBotTocen,
          tg_bot_questions: questionsArray,
        }),
      });
  
      if (response.ok) {
        setStatus("Выполнено");
        setBalance(balance - cost);
      } else {
        setStatus("Ошибка при выполнении рассылки.");
      }
    } catch (error) {
      console.error("Ошибка:", error);
      setStatus("Ошибка при выполнении рассылки.");
    }
  };
  

  return (
    <div style={styles.mainContainer}>
      <Sidebar />
      <div style={styles.container}>
        <h1 style={styles.title}>Рассылка</h1>

        <label style={styles.label}>Выберите вакансию</label>
        <select
          style={styles.input}
          value={selectedVacancy}
          onChange={(e) => setSelectedVacancy(e.target.value)}
        >
          <option value="">Выберите вакансию</option>
          {vacancies.map((vacancy) => (
            <option key={vacancy.id} value={vacancy.title}>
              {vacancy.title}
            </option>
          ))}
        </select>

        {/* Остальные поля */}
        <label style={styles.label}>Введите пользователей для парсинга</label>
        <textarea
          style={styles.textarea}
          value={userLinks}
          onChange={handleUserLinksChange}
          onKeyDown={handleKeyDown}
          placeholder="Введите пользователей (например: username)"
        ></textarea>


        <label style={styles.label}>Токен бота</label>
        <textarea
          style={styles.textarea}
          value={userBotTocen}
          onChange={(e) => setUserBotTocen(e.target.value)}
          placeholder="Токен бота"
        ></textarea>

        <label style={styles.label}>Вопросы</label>
        <textarea
          style={styles.textarea}
          value={questionsUser}
          onChange={(e) => setQuestionsUser(e.target.value)}
          placeholder="Параметры которые бот спросит у пользователя (Каждый вопрос вводится с новой строки)"
        ></textarea>

        <label style={styles.label}>Описание бота</label>
        <textarea
          style={styles.textarea}
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Введите описание"
        ></textarea>

        <div>
          <p style={styles.cost}>
            Стоимость рассылки: <strong>{cost} рублей</strong>
          </p>
        </div>

        <button style={styles.button} onClick={handleCalculateCost}>
          Рассчитать стоимость
        </button>
        <button style={styles.button} onClick={handleSubmit}>
          Отправить
        </button>

        {status && (
          <p
            style={{
              ...styles.status,
              color: status === "Выполнено" ? "green" : "red",
            }}
          >
            {status}
          </p>
        )}
      </div>
    </div>
  );
};

const styles = {
  mainContainer: {
    display: "flex",
    flexDirection: "row",
  },
  container: {
    padding: "20px",
    width: "100%",
    fontFamily: "ManropeRegular",
  },
  title: {
    fontSize: "24px",
    marginBottom: "20px",
  },
  label: {
    fontSize: "18px",
    margin: "10px 0",
  },
  input: {
    fontFamily: "ManropeRegular",
    padding: "10px",
    fontSize: "16px",
    marginTop: "15px",
    width: "100%",
    marginBottom: "20px",
    borderRadius: "4px",
    border: "1px solid #ccc",
  },
  textarea: {
    padding: "10px",
    fontSize: "16px",
    marginTop: "15px",
    width: "100%",
    height: "60px",
    borderRadius: "4px",
    border: "1px solid #ccc",
    marginBottom: "20px",
  },
  cost: {
    fontSize: "18px",
    marginBottom: "20px",
  },
  button: {
    padding: "10px 20px",
    fontSize: "16px",
    backgroundColor: "#4B70FF",
    color: "#fff",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
    marginRight: "10px",
  },
  status: {
    fontSize: "16px",
    marginTop: "20px",
  },
};

export default Mailing;
