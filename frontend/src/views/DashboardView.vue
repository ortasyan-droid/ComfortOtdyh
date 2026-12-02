
<script setup>
import {
  Plane,
  Users,
  Globe,
  Hotel,
  TrendingUp,
  CalendarDays,
  ArrowUpRight
} from 'lucide-vue-next'

const statistics = [
  {
    title: 'Всего туров',
    value: '128',
    change: '+12%',
    icon: Plane
  },
  {
    title: 'Клиенты',
    value: '356',
    change: '+8%',
    icon: Users
  },
  {
    title: 'Страны',
    value: '42',
    change: '+3%',
    icon: Globe
  },
  {
    title: 'Отели',
    value: '94',
    change: '+6%',
    icon: Hotel
  }
]

const activities = [
  { name: 'Анна Смирнова', action: 'Добавлен новый клиент', date: 'Сегодня, 12:30' },
  { name: 'Иван Петров', action: 'Создан новый тур', date: 'Сегодня, 11:15' },
  { name: 'Мария Иванова', action: 'Обновлена информация о клиенте', date: 'Вчера, 16:40' }
]
</script>

<template>
  <div class="app-layout">
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-icon">
          <Plane :size="23" />
        </div>
        <div>
          <h2>КомфортОтдых</h2>
          <span>Панель управления</span>
        </div>
      </div>

      <div class="menu-caption">ГЛАВНОЕ МЕНЮ</div>

      <nav class="navigation">
        <a href="#" class="nav-item active">
          <TrendingUp :size="19" />
          <span>Главная</span>
        </a>
        <a href="#" class="nav-item">
          <Globe :size="19" />
          <span>Страны</span>
        </a>
        <a href="#" class="nav-item">
          <Users :size="19" />
          <span>Клиенты</span>
        </a>
        <a href="#" class="nav-item">
          <Plane :size="19" />
          <span>Туры</span>
        </a>
        <a href="#" class="nav-item">
          <Hotel :size="19" />
          <span>Отели</span>
        </a>
      </nav>

      <div class="sidebar-bottom">
        <div class="user-avatar">А</div>
        <div class="user-info">
          <strong>Администратор</strong>
          <span>Управление системой</span>
        </div>
      </div>
    </aside>

    <main class="main-content">
      <header class="topbar">
        <div>
          <span class="breadcrumb">Рабочее пространство /</span>
          <strong>Главная</strong>
        </div>
        <div class="topbar-date">
          <CalendarDays :size="18" />
          <span>Панель управления</span>
        </div>
      </header>

      <section class="page-content">
        <div class="welcome">
          <div>
            <span class="eyebrow">ОБЗОР СИСТЕМЫ</span>
            <h1>Добро пожаловать!</h1>
            <p>Здесь собрана основная информация о работе туристической компании.</p>
          </div>
          <div class="welcome-icon">
            <Plane :size="42" />
          </div>
        </div>

        <div class="section-heading">
          <div>
            <h2>Основные показатели</h2>
            <p>Краткая статистика системы</p>
          </div>
        </div>

        <div class="stats-grid">
          <article
            v-for="item in statistics"
            :key="item.title"
            class="stat-card"
          >
            <div class="stat-top">
              <div class="stat-icon">
                <component :is="item.icon" :size="21" />
              </div>
              <span class="stat-change">
                <TrendingUp :size="14" />
                {{ item.change }}
              </span>
            </div>
            <div class="stat-value">{{ item.value }}</div>
            <div class="stat-title">{{ item.title }}</div>
          </article>
        </div>

        <div class="section-heading activity-heading">
          <div>
            <h2>Последние действия</h2>
            <p>Недавние изменения в системе</p>
          </div>
          <button class="outline-button">Все действия</button>
        </div>

        <div class="activity-card">
          <div
            v-for="activity in activities"
            :key="activity.name + activity.date"
            class="activity-row"
          >
            <div class="activity-avatar">
              {{ activity.name.charAt(0) }}
            </div>
            <div class="activity-description">
              <strong>{{ activity.name }}</strong>
              <span>{{ activity.action }}</span>
            </div>
            <div class="activity-date">{{ activity.date }}</div>
            <ArrowUpRight :size="18" class="activity-arrow" />
          </div>
        </div>
      </section>
    </main>
  </div>
</template>
