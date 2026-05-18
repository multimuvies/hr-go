import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { jwtDecode } from "jwt-decode"; // Исправлено название импорта
import Sidebar from "../../components/Sidebar/Sidebar";
import API_BASE_URL from "../../config";

const Vacancies = () => {
  const [serverVacancies, setServerVacancies] = useState([]);
  const [userVacancies, setUserVacancies] = useState([]);
  const [newVacancy, setNewVacancy] = useState({ title: "", description: "" });
  const [status, setStatus] = useState("");
  const navigate = useNavigate();


  const getUserIdFromToken = () => {
    const token = localStorage.getItem("access_token");
    if (token) {
      try {
        const decoded = jwtDecode(token); // Декодируем токен
        return decoded.id; // Предполагаем, что в токене есть поле user_id
      } catch (error) {
        console.error("Ошибка при декодировании токена:", error);
      }
    }
    return null;
  };

  // Загружаем серверные вакансии
  useEffect(() => {
    const fetchServerVacancies = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/vacancy/get_vacancies/`);
        if (response.ok) {
          const data = await response.json();
          setServerVacancies(data.vacancies);
        } else {
          console.error("Ошибка при загрузке серверных вакансий");
        }
      } catch (error) {
        console.error("Ошибка при запросе серверных вакансий:", error);
      }
    };

    fetchServerVacancies();
  }, []);

  // Загружаем вакансии пользователя
  useEffect(() => {
    const fetchUserVacancies = async () => {
      const userId = getUserIdFromToken();
      const token = localStorage.getItem("access_token");
      if (!userId) {
        console.error("user_id не найден в токене");
        return;
      }

      try {
        const response = await fetch(`${API_BASE_URL}/vacancy/get_user_vacancies/`, {
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
        });
        if (response.ok) {
          const data = await response.json();
          setUserVacancies(data.vacancies);
        } else {
          console.error("Ошибка при загрузке пользовательских вакансий");
        }
      } catch (error) {
        console.error("Ошибка при запросе пользовательских вакансий:", error);
      }
    };

    fetchUserVacancies();
  }, []);

  // Обработчик добавления новой вакансии
  const handleAddVacancy = async (e) => {
    e.preventDefault();

    const token = localStorage.getItem("access_token");
    if (!token) {
      setStatus("Вы не авторизованы. Пожалуйста, войдите.");
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/vacancy/create/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: newVacancy.title,
          description: newVacancy.description,
          type: 0, // Тип вакансии
          bot_link: "https://example.com/bot", // Добавьте реальную ссылку
          analyzer_link: "https://example.com/analyzer", // Добавьте реальную ссылку
        }),
      });

      if (response.ok) {
        const data = await response.json();
        setUserVacancies((prev) => [...prev, data]);
        setNewVacancy({ title: "", description: "" });
      } else if (response.status === 401) {
        setStatus("Вы не авторизованы. Проверьте токен или войдите заново.");
      } else {
        console.error("Ошибка при создании вакансии", await response.text());
      }
    } catch (error) {
      console.error("Ошибка при запросе создания вакансии:", error);
      setStatus("Что-то пошло не так. Попробуйте снова.");
    }
  };
  const handleDeleteVacancy = async (vacancyId) => {
    const token = localStorage.getItem("access_token");
    if (!token) {
      setStatus("Вы не авторизованы. Пожалуйста, войдите.");
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/vacancy/delete/`, {
        method: "DELETE",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ id: vacancyId }), // Тело запроса
      });

      if (response.ok) {
        setUserVacancies((prev) => prev.filter((v) => v.vacancy_id !== vacancyId));
        setStatus("Вакансия успешно удалена!");
      } else {
        const errorData = await response.json();
        setStatus(errorData.message || "Ошибка при удалении вакансии.");
      }
    } catch (error) {
      console.error("Ошибка при запросе удаления вакансии:", error);
      setStatus("Что-то пошло не так. Попробуйте снова.");
    }
  };



  const handleAnalyzeClick = (vacancy) => {
    navigate("/resume", { state: { selectedVacancy: vacancy.title } });
  };

  return (
    <div style={styles.mainContainer}>
      <Sidebar />
      <div style={styles.container}>
        <h1 style={styles.title}>Добавить вакансию</h1>
        <form style={styles.form} onSubmit={handleAddVacancy}>
          <input
            type="text"
            placeholder="Название вакансии"
            value={newVacancy.title}
            onChange={(e) => setNewVacancy({ ...newVacancy, title: e.target.value })}
            style={styles.input}
            required
          />
          <textarea
            placeholder="Описание вакансии"
            value={newVacancy.description}
            onChange={(e) => setNewVacancy({ ...newVacancy, description: e.target.value })}
            style={styles.textarea}
            required
          />
          <button type="submit" style={styles.button}>
            Добавить вакансию
          </button>
        </form>

        <h1 style={styles.title}>Серверные вакансии</h1>
        <div style={styles.grid}>
          {serverVacancies.length > 0 ? (
            serverVacancies.map((vacancy) => (
              <div key={vacancy.vacancy_id} style={styles.card}>
                <h2 style={styles.cardTitle}>{vacancy.title}</h2>
                <p style={styles.description}>{vacancy.description}</p>
                <button
                  style={styles.button}
                  onClick={() => handleAnalyzeClick(vacancy)}
                >
                  Анализировать резюме
                </button>
              </div>
            ))
          ) : (
            <p style={styles.status}>Нет серверных вакансий</p>
          )}
        </div>

        <h1 style={styles.title}>Ваши вакансии</h1>
        <div style={styles.grid}>
          {userVacancies.length > 0 ? (
            userVacancies.map((vacancy) => (
              <div key={vacancy.vacancy_id} style={styles.card}>
                <h2 style={styles.cardTitle}>{vacancy.title}</h2>
                <p style={styles.description}>{vacancy.description}</p>
                <button
                  style={styles.button}
                  onClick={() => handleAnalyzeClick(vacancy)}
                >
                  Анализировать резюме
                </button>
                <button
                  style={{ ...styles.button, backgroundColor: "red", marginTop: "10px" }}
                  onClick={() => handleDeleteVacancy(vacancy.vacancy_id)}
                >
                  Удалить
                </button>
              </div>
            ))
          ) : (
            <p style={styles.status}>У вас пока нет вакансий</p>
          )}
        </div>
      </div>
    </div>
  );
};

const styles = {
  mainContainer: {
    display: "flex",
    flexDirection: "row",
    fontFamily: "ManropeRegular"
  },
  container: {
    padding: "20px",
    fontFamily: "ManropeRegular",
  },
  title: {
    fontSize: "24px",
    marginBottom: "20px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fill, minmax(220px, 1fr))",
    gap: "40px",
  },
  card: {
    backgroundColor: "#fff",
    borderRadius: "8px",
    boxShadow: "0px 4px 10px rgba(0, 0, 0, 0.1)",
    padding: "20px",
    textAlign: "center",
  },
  cardTitle: {
    fontSize: "18px",
    marginBottom: "10px",
  },
  description: {
    fontSize: "14px",
    color: "#666",
    marginBottom: "20px",
  },
  button: {
    padding: "10px 15px",
    backgroundColor: "#4B70FF",
    color: "#fff",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
    textDecoration: "none",
  },
  status: {
    fontSize: "16px",
    marginTop: "20px",
    color: "red",
  },
  form: {
    marginBottom: "20px",
  },
  input: {
    width: "100%",
    marginBottom: "10px",
    padding: "10px",
    borderRadius: "4px",
    border: "1px solid #ccc",
  },
  textarea: {
    width: "100%",
    marginBottom: "10px",
    padding: "10px",
    borderRadius: "4px",
    border: "1px solid #ccc",
    resize: "none",
  },
};

export default Vacancies;
