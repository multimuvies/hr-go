import React, { useState } from "react";
import Sidebar from "../../components/Sidebar/Sidebar";
import API_BASE_URL from "../../config";

const UserParsing = () => {
  const [chatLink, setChatLink] = useState("");
  const [status, setStatus] = useState("");
  const [downloadUrl, setDownloadUrl] = useState(null); // Новое состояние для URL файла

  const handleSubmit = async (e) => {
    e.preventDefault();

    const token = localStorage.getItem("access_token");
    if (!token) {
      setStatus("Вы не авторизованы.");
      return;
    }

    if (!chatLink.trim()) {
      setStatus("Введите ссылку на чат.");
      return;
    }

    setStatus("Отправка данных и ожидание ответа от сервера...");
    setDownloadUrl(null); // Сбрасываем URL перед новым запросом

    try {
      const response = await fetch(`${API_BASE_URL}/parse/members`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ chat: chatLink.trim() }),
      });

      if (response.ok) {
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        setDownloadUrl(url); // Сохраняем URL для скачивания

        setStatus("Файл с результатами парсинга готов! Нажмите кнопку ниже, чтобы скачать.");
      } else {
        const errorData = await response.json();
        setStatus(errorData.message || "Ошибка отправки данных.");
      }
    } catch (error) {
      console.error("Ошибка:", error);
      setStatus("Ошибка соединения с сервером.");
    }
  };

  const handleDownload = () => {
    if (downloadUrl) {
      const a = document.createElement("a");
      a.style.display = "none";
      a.href = downloadUrl;
      a.download = "Users.txt"; 

      document.body.appendChild(a);
      a.click(); 

      window.URL.revokeObjectURL(downloadUrl); 
      document.body.removeChild(a); 
      setDownloadUrl(null); // Сбрасываем URL после скачивания
      setStatus("Файл с результатами скачен!"); 
    }
  };

  return (
    <div style={styles.mainContainer}>
      <Sidebar />
      <div style={styles.container}>
        <h2 style={styles.title}>Парсинг участников чатов</h2>
        <form style={styles.form} onSubmit={handleSubmit}>
          <label style={styles.label}>Ссылка на чат</label>
          <input
            type="text"
            style={styles.input}
            placeholder="Введите ссылку на чат"
            value={chatLink}
            onChange={(e) => setChatLink(e.target.value)}
          />
          <button type="submit" style={styles.button}>
            Отправить
          </button>
        </form>
        {status && (
          <p
            style={{
              ...styles.status,
              color: status.includes("успешно") ? "green" : "red",
            }}
          >
            {status}
          </p>
        )}
        {/* Кнопка для скачивания файла, если downloadUrl установлен */}
        {downloadUrl && (
          <button onClick={handleDownload} style={styles.downloadButton}>
            Скачать файл
          </button>
        )}
      </div>
    </div>
  );
};

const styles = {
  mainContainer: {
    display: "flex",
    flexDirection: "row",
    minHeight: "100vh",
    backgroundColor: "#f5f7fa",
    fontFamily: "ManropeRegular",
  },
  container: {
    padding: "30px 40px",
    width: "100%",
    fontFamily: "ManropeRegular",
  },
  title: {
    fontSize: "24px",
    fontWeight: "bold",
    marginBottom: "20px",
    color: "#333",
  },
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "20px",
    maxWidth: "400px",
  },
  label: {
    fontSize: "18px",
    color: "#555",
    fontWeight: "500",
  },
  input: {
    padding: "10px",
    fontSize: "16px",
    borderRadius: "4px",
    border: "1px solid #ccc",
    width: "100%",
    boxSizing: "border-box",
  },
  button: {
    padding: "10px 20px",
    fontSize: "16px",
    backgroundColor: "#4B70FF",
    color: "#fff",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
    transition: "background-color 0.3s",
  },
  downloadButton: {
    marginTop: "20px",
    padding: "10px 20px",
    fontSize: "16px",
    backgroundColor: "#28a745",
    color: "#fff",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
    transition: "background-color 0.3s",
  },
  status: {
    marginTop: "20px",
    fontSize: "16px",
    fontWeight: "500",
  },
};

export default UserParsing;
