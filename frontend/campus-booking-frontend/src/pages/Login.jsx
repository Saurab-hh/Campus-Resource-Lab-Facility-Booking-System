import { useState } from 'react'
import { Link, Navigate, useLocation } from 'react-router-dom'
import { GraduationCap, Loader2 } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { parseError } from '../utils/format'
import ErrorAlert from '../components/ErrorAlert'
import SuccessAlert from '../components/SuccessAlert'

export default function Login() {
  const { user, login } = useAuth()
  const location = useLocation()
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)

  // Already logged in? Go straight to the dashboard.
  const redirectTo = location.state?.from || '/'
  if (user) return <Navigate to={redirectTo} replace />

  async function handleSubmit(e) {
    e.preventDefault()
    setError('')
    setSubmitting(true)
    try {
      await login(username.trim(), password)
      // The <Navigate> above sends the user onward as soon as they are logged in
    } catch (err) {
      setError(parseError(err).message)
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div className="flex min-h-screen">
      {/* Left panel: product description (hidden on small screens) */}
      <div className="hidden w-5/12 flex-col justify-between bg-navy-900 p-10 text-white lg:flex">
        <div className="flex items-center gap-2.5">
          <GraduationCap className="h-7 w-7 text-teal-400" />
          <span className="text-lg font-semibold">Campus Booking</span>
        </div>
        <div>
          <h2 className="text-2xl font-semibold leading-snug">
            Book classrooms, labs and seminar halls without the paperwork.
          </h2>
          <ul className="mt-6 space-y-3 text-sm text-navy-200">
            <li className="border-l-2 border-teal-400 pl-3">Check a room is free before you request it</li>
            <li className="border-l-2 border-teal-400 pl-3">Track every request from pending to approved</li>
            <li className="border-l-2 border-teal-400 pl-3">Clashes with the timetable are caught automatically</li>
          </ul>
        </div>
        <p className="text-xs text-navy-400">Resource, Lab &amp; Facility Booking Platform</p>
      </div>

      {/* Right panel: form */}
      <div className="flex flex-1 items-center justify-center px-6 py-10">
        <div className="w-full max-w-sm">
          <h1 className="text-2xl font-semibold text-navy-900">Sign in</h1>
          <p className="mt-1 text-sm text-slate-500">Use your campus account to continue.</p>

          <div className="mt-6 space-y-4">
            {location.state?.registered && (
              <SuccessAlert message="Account created. You can sign in now." />
            )}
            <ErrorAlert message={error} />
          </div>

          <form onSubmit={handleSubmit} className="mt-4 space-y-4">
            <div>
              <label className="label" htmlFor="username">Username</label>
              <input
                id="username"
                className="input"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                autoComplete="username"
                required
              />
            </div>
            <div>
              <label className="label" htmlFor="password">Password</label>
              <input
                id="password"
                type="password"
                className="input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                autoComplete="current-password"
                required
              />
            </div>
            <button type="submit" className="btn-primary w-full" disabled={submitting}>
              {submitting && <Loader2 className="h-4 w-4 animate-spin" />}
              {submitting ? 'Signing in…' : 'Sign in'}
            </button>
          </form>

          <p className="mt-6 text-center text-sm text-slate-500">
            New here?{' '}
            <Link to="/register" className="font-medium text-teal-700 hover:underline">
              Create an account
            </Link>
          </p>
        </div>
      </div>
    </div>
  )
}
