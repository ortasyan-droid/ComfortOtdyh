
<script setup>
import {
  Globe2,
  Users,
  Plane,
  Hotel,
  ArrowUpRight,
  Plus
} from 'lucide-vue-next'

const sections = [
  {
    title: 'Страны',
    description: 'Список стран и направлений',
    icon: Globe2,
    to: '/admin/countries'
  },
  {
    title: 'Клиенты',
    description: 'Контактные данные и заявки',
    icon: Users,
    to: '/admin/clients'
  },
  {
    title: 'Туры',
    description: 'Номера туров и направления',
    icon: Plane,
    to: '/admin/tours'
  },
  {
    title: 'Отели и номера',
    description: 'Информация о размещении',
    icon: Hotel,
    to: '/admin/hotels'
  }
]
</script>

<template>
  <div class="dashboard-page">
    <div class="page-heading">
      <div>
        <div class="eyebrow">РАБОЧЕЕ ПРОСТРАНСТВО</div>
        <h1>Панель управления</h1>
        <p>Добро пожаловать в систему управления «КомфортОтдых».</p>
      </div>

      <span class="date-label">
        {{ new Date().toLocaleDateString('ru-RU', {
          day: 'numeric',
          month: 'long',
          year: 'numeric'
        }) }}
      </span>
    </div>

    <div class="welcome-panel">
      <div>
        <span>КОМФОРТ ОТДЫХ</span>
        <h2>Путешествия начинаются с хорошей организации.</h2>
        <p>
          Управляйте направлениями, турами и клиентами
          в одном рабочем пространстве.
        </p>
      </div>
        <div class="welcome-decoration">
          <Plane :size="76" :stroke-width="1" />
        </div>
    </div>

    <div class="section-heading">
      <div>
        <h2>Разделы системы</h2>
        <p>Выберите раздел для работы</p>
      </div>
    </div>

    <div class="section-grid">
      <router-link
        v-for="item in sections"
        :key="item.to"
        :to="item.to"
        class="section-card"
      >
        <div class="section-icon">
          <component :is="item.icon" :size="22" />
        </div>

        <div class="section-card-text">
          <h3>{{ item.title }}</h3>
          <p>{{ item.description }}</p>
        </div>

        <ArrowUpRight class="section-arrow" :size="19" />
      </router-link>
    </div>

    <div class="dashboard-note">
      <div class="note-icon"><Plus :size="19" /></div>
      <div>
        <strong>Начните с наполнения системы</strong>
        <p>
          Добавьте страны, затем создайте туры и привяжите к ним клиентов.
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.eyebrow {
  color: #b47763;
  font-size: 10px;
  letter-spacing: 1.6px;
  margin-bottom: 10px;
}

.page-heading {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 28px;
}

h1 {
  margin: 0;
  font-family: Georgia, serif;
  font-size: clamp(29px, 4vw, 38px);
  font-weight: 400;
}

.page-heading p,
.section-heading p {
  margin: 9px 0 0;
  color: #8d8982;
  font-size: 14px;
}

.date-label {
  color: #8d8982;
  font-size: 13px;
}

.welcome-panel {
  min-height: 220px;
  padding: 35px 40px;
  border-radius: 4px;
  background: #eee2da;
  display: flex;
  align-items: center;
  justify-content: space-between;
  overflow: hidden;
  position: relative;
}

.welcome-panel span {
  color: #a56b58;
  font-size: 10px;
  letter-spacing: 2px;
}

.welcome-panel h2 {
  max-width: 510px;
  margin: 15px 0 10px;
  color: #443b36;
  font-family: Georgia, serif;
  font-size: clamp(24px, 3vw, 34px);
  font-weight: 400;
  line-height: 1.2;
}

.welcome-panel p {
  max-width: 480px;
  margin: 0;
  color: #786c64;
  font-size: 14px;
  line-height: 1.6;
}

.welcome-decoration {
  color: #bd8a75;
  opacity: .7;
  transform: rotate(-12deg);
  margin: 0 35px;
}

.section-heading {
  margin: 38px 0 18px;
}

.section-heading h2 {
  margin: 0;
  font-family: Georgia, serif;
  font-size: 24px;
  font-weight: 400;
}

.section-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}

.section-card {
  min-height: 105px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  background: #fff;
  border: 1px solid #eeeae4;
  color: inherit;
  text-decoration: none;
  transition: .2s;
}

.section-card:hover {
  border-color: #d3a18e;
  transform: translateY(-2px);
}

.section-icon,
.note-icon {
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  display: grid;
  place-items: center;
  color: #a66c59;
  background: #f8efeb;
}

.section-card-text {
  min-width: 0;
  flex: 1;
}

.section-card h3 {
  margin: 0;
  font-size: 15px;
  font-weight: 600;
}

.section-card p {
  margin: 6px 0 0;
  color: #99938b;
  font-size: 12px;
}

.section-arrow {
  color: #b9afa6;
}

.dashboard-note {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-top: 28px;
  padding: 18px 20px;
  background: #fff;
  border: 1px solid #eeeae4;
}

.dashboard-note strong {
  font-size: 13px;
}

.dashboard-note p {
  margin: 5px 0 0;
  color: #918b83;
  font-size: 12px;
}

@media (max-width: 650px) {
  .page-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .welcome-panel {
    padding: 26px 23px;
  }

  .welcome-decoration {
    display: none;
  }

  .section-grid {
    grid-template-columns: 1fr;
  }
}
</style>
