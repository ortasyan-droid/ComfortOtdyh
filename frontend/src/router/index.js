import { createRouter, createWebHistory } from 'vue-router'

import PublicLayout from '../layouts/PublicLayout.vue'
import HomeView from '../views/public/HomeView.vue'
import PlaceholderView from '../views/public/PlaceholderView.vue'
import ToursCatalogView from '../views/public/ToursCatalogView.vue'
import TourDetailView from '../views/public/TourDetailView.vue'
import DashboardView from '../views/DashboardView.vue'
import LoginView from '../views/public/LoginView.vue'
import RegisterView from '../views/public/RegisterView.vue'
import AccountView from '../views/public/AccountView.vue'

import ToursView from '../views/admin/ToursView.vue'
import CountriesView from '../views/admin/CountriesView.vue'
import ClientsView from '../views/admin/ClientsView.vue'

import { isAuthenticated, isAdmin } from '../services/auth'

const routes = [
  {
    path: '/',
    component: PublicLayout,
    children: [
      {
        path: '',
        name: 'home',
        component: HomeView
      },
      {
        path: 'tours',
        name: 'tours',
        component: ToursCatalogView
      },
      {
        path: 'tours/:id',
        name: 'tour-detail',
        component: TourDetailView
      },
      {
        path: 'countries',
        name: 'countries',
        component: PlaceholderView,
        meta: {
          title: 'Страны и направления',
          description: 'Страны и туристические направления.'
        }
      },
      {
        path: 'hotels',
        name: 'hotels',
        component: PlaceholderView,
        meta: {
          title: 'Отели',
          description: 'Информация об отелях.'
        }
      },
      {
        path: 'login',
        name: 'login',
        component: LoginView
      },
      {
        path: 'register',
        name: 'register',
        component: RegisterView
      },
      {
        path: 'account',
        name: 'account',
        component: AccountView,
        meta: {
          title: 'Личный кабинет',
          requiresAuth: true
        }
      }
    ]
  },
  {
    path: '/admin',
    component: DashboardView,
    meta: {
      requiresAuth: true,
      requiresAdmin: true
    },
    children: [
      {
        path: '',
        redirect: { name: 'admin-tours' }
      },
      {
        path: 'tours',
        name: 'admin-tours',
        component: ToursView
      },
      {
        path: 'countries',
        name: 'admin-countries',
        component: CountriesView
      },
      {
        path: 'clients',
        name: 'admin-clients',
        component: ClientsView,
        meta: {
          title: 'Клиенты'
        }
      },
      {
        path: 'hotels',
        name: 'admin-hotels',
        component: PlaceholderView,
        meta: {
          title: 'Отели'
        }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  }
})

router.beforeEach((to) => {
  const authenticated = isAuthenticated()
  const admin = isAdmin()

  const requiresAuth = to.matched.some(
    record => record.meta.requiresAuth
  )

  const requiresAdmin = to.matched.some(
    record => record.meta.requiresAdmin
  )

  if (requiresAuth && !authenticated) {
    return {
      name: 'login',
      query: { redirect: to.fullPath }
    }
  }

  if (requiresAdmin && authenticated && !admin) {
    return { name: 'home' }
  }

  if (
    (to.name === 'login' || to.name === 'register') &&
    authenticated
  ) {
    return admin ? { name: 'admin-tours' } : { name: 'account' }
  }
})

export default router
