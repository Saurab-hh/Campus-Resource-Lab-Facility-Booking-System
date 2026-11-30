import { useState } from 'react'
import { NavLink, Outlet, useNavigate } from 'react-router-dom'
import {
  LayoutDashboard,
  Building2,
  CalendarClock,
  CalendarPlus,
  ClipboardList,
  CalendarDays,
  ClipboardCheck,
  SlidersHorizontal,
  LogOut,
  Menu,
  X,
  GraduationCap,
} from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { ROLE_LABELS } from '../utils/format'

const mainLinks = [
  { to: '/', label: 'Dashboard', icon: LayoutDashboard, end: true },
  { to: '/resources', label: 'Resources', icon: Building2 },
  { to: '/availability', label: 'Check Availability', icon: CalendarClock },
  { to: '/bookings/new', label: 'New Booking', icon: CalendarPlus },
  { to: '/bookings', label: 'My Bookings', icon: ClipboardList, end: true },
  { to: '/timetable', label: 'Timetable', icon: CalendarDays },
]

const adminLinks = [
  { to: '/admin/approvals', label: 'Booking Approvals', icon: ClipboardCheck },
  { to: '/admin/resources', label: 'Manage Resources', icon: SlidersHorizontal },
]

function SidebarLink({ link, onClick }) {
  const Icon = link.icon
  return (
    <NavLink
      to={link.to}
      end={link.end}
      onClick={onClick}
      className={({ isActive }) =>
        `flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors ${
          isActive
            ? 'bg-white/10 text-white shadow-[inset_3px_0_0_0_#2dd4bf]'
            : 'text-navy-200 hover:bg-white/5 hover:text-white'
        }`
      }
    >
      <Icon className="h-4 w-4" />
      {link.label}
    </NavLink>
  )
}

export default function Layout() {
  const { user, logout, isAdmin } = useAuth()
  const navigate = useNavigate()
  const [menuOpen, setMenuOpen] = useState(false)

  function handleLogout() {
    logout()
    navigate('/login')
  }

  const displayName = [user.first_name, user.last_name].filter(Boolean).join(' ') || user.username

  const sidebar = (
    <div className="flex h-full flex-col bg-navy-900 text-white">
      <div className="flex items-center gap-2.5 border-b border-white/10 px-5 py-4">
        <GraduationCap className="h-6 w-6 text-teal-400" />
        <div className="leading-tight">
          <p className="text-sm font-semibold">Campus Booking</p>
          <p className="text-xs text-navy-300">Resources &amp; Facilities</p>
        </div>
      </div>

      <nav className="flex-1 space-y-1 overflow-y-auto px-3 py-4">
        {mainLinks.map((link) => (
          <SidebarLink key={link.to} link={link} onClick={() => setMenuOpen(false)} />
        ))}

        {isAdmin && (
          <>
            <p className="px-3 pb-1 pt-5 text-xs font-semibold uppercase tracking-wider text-navy-400">
              Administration
            </p>
            {adminLinks.map((link) => (
              <SidebarLink key={link.to} link={link} onClick={() => setMenuOpen(false)} />
            ))}
          </>
        )}
      </nav>
    </div>
  )

  return (
    <div className="min-h-screen">
      {/* Sidebar: fixed on large screens, slide-over drawer on tablets */}
      <aside className="fixed inset-y-0 left-0 z-30 hidden w-60 lg:block">{sidebar}</aside>

      {menuOpen && (
        <div className="fixed inset-0 z-40 lg:hidden">
          <div className="absolute inset-0 bg-navy-900/50" onClick={() => setMenuOpen(false)} />
          <aside className="absolute inset-y-0 left-0 w-64">
            {sidebar}
            <button
              onClick={() => setMenuOpen(false)}
              className="absolute right-3 top-4 text-navy-200"
              aria-label="Close menu"
            >
              <X className="h-5 w-5" />
            </button>
          </aside>
        </div>
      )}

      <div className="lg:pl-60">
        <header className="sticky top-0 z-20 flex h-14 items-center justify-between border-b border-slate-200 bg-white px-4 sm:px-6">
          <button
            onClick={() => setMenuOpen(true)}
            className="rounded-md p-1.5 text-slate-600 hover:bg-slate-100 lg:hidden"
            aria-label="Open menu"
          >
            <Menu className="h-5 w-5" />
          </button>
          <p className="hidden text-sm text-slate-500 lg:block">
            {new Date().toLocaleDateString('en-IN', {
              weekday: 'long',
              day: 'numeric',
              month: 'long',
              year: 'numeric',
            })}
          </p>

          <div className="flex items-center gap-4">
            <div className="text-right leading-tight">
              <p className="text-sm font-medium text-slate-900">{displayName}</p>
              <p className="text-xs text-slate-500">
                {ROLE_LABELS[user.role] || user.role}
                {user.department ? ` · ${user.department}` : ''}
              </p>
            </div>
            <button onClick={handleLogout} className="btn-secondary btn-sm">
              <LogOut className="h-3.5 w-3.5" />
              Logout
            </button>
          </div>
        </header>

        <main className="mx-auto max-w-6xl px-4 py-6 sm:px-6">
          <Outlet />
        </main>
      </div>
    </div>
  )
}
