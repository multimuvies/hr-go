import React, { useEffect, useState } from 'react';
import Sidebar from '../../components/Sidebar/Sidebar';
import API_BASE_URL from '../../config';

const StatisticsCard = ({ title, value }) => {
  return (
    <div style={styles.statisticsCard}>
      <p style={styles.statisticsCardTitle}>{title}</p>
      <h1 style={styles.statisticsCardValue}>
        {value !== undefined && value !== null
          ? typeof value === 'object'
            ? JSON.stringify(value)
            : value
          : 'Нет данных'}
      </h1>
    </div>
  );
};

const StatisticsPage = () => {
  const [mailingStats, setMailingStats] = useState({
    unique_contacts_received: 0,
    users_messaged_by_vacancy: 0,
  });
  const [parsingStats, setParsingStats] = useState({
    users: 0,
    users_vacancy: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('access_token');

    const fetchData = async () => {
      try {
        const [mailingResponse, parsingResponse] = await Promise.all([
          fetch(`${API_BASE_URL}/mailing/stats`, {
            method: 'POST',
            headers: {
              Authorization: `Bearer ${token}`,
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({}),
          }),
          fetch(`${API_BASE_URL}/parse/stats`, {
            method: 'POST',
            headers: {
              Authorization: `Bearer ${token}`,
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({}),
          }),
        ]);

        if (!mailingResponse.ok || !parsingResponse.ok) {
          throw new Error('Ошибка при запросе данных');
        }

        const mailingData = await mailingResponse.json();
        const parsingData = await parsingResponse.json();

        console.log("Mailing Data:", mailingData);
        console.log("Parsing Data:", parsingData);

        // Проверяем, что данные корректные
        setMailingStats({
          unique_contacts_received: mailingData.unique_contacts_received || 0,
          users_messaged_by_vacancy: mailingData.total_users_messaged || 0,
        });

        setParsingStats({
          users: parsingData.users || 0,
          users_vacancy: parsingData.users_vacancy || 0,
        });
      } catch (error) {
        console.error('Ошибка при загрузке данных:', error);
        setMailingStats({});
        setParsingStats({});
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);


  return (
    <div style={styles.mainContainer}>
      <Sidebar />
      <div style={styles.container}>
        <h2 style={styles.title}>Статистика</h2>
        <div style={styles.statisticsGrid}>
          <StatisticsCard 
            title="Количество уникальных контактов, полученных через рассылку" 
            value={mailingStats.unique_contacts_received} 
          />
          <StatisticsCard 
            title="Количество пользователей, которые получили сообщения по вакансиям" 
            value={mailingStats.users_messaged_by_vacancy} 
          />
          <StatisticsCard 
            title="Общее количество пользователей (парсинг)" 
            value={parsingStats.users} 
          />
          <StatisticsCard 
            title="Количество уникальных пользователей по вакансиям (парсинг)" 
            value={parsingStats.users_vacancy} 
          />
        </div>
      </div>
    </div>
  );
};

const styles = {
  mainContainer: {
    display: 'flex',
    flexDirection: 'row',
  },
  container: {
    padding: '20px',
    width: '100%',
    fontFamily: "ManropeRegular",
  },
  title: {
    fontSize: '30px',
    marginBottom: '40px',
  },
  statisticsGrid: {
    display: 'grid',
    gridTemplateColumns: '1fr 1fr',
    gap: '20px',
  },
  statisticsCard: {
    padding: '20px',
    backgroundColor: '#fff',
    border: '1px solid #ccc',
    borderRadius: '8px',
  },
  statisticsCardTitle: {
    fontSize: '18px',
    marginBottom: '10px',
  },
  statisticsCardValue: {
    fontSize: '20px',
    fontWeight: 'bold',
    color: '#333',
  },
};

export default StatisticsPage;
