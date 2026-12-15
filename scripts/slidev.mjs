#!/usr/bin/env node
/**
 * Runs the Slidev CLI with the Node 25 localStorage workaround.
 *
 * Node 25 exposes a global `localStorage` that throws unless a backing file is
 * given, and `@typescript/vfs` (a transitive Slidev dependency) touches it at
 * import time, which kills both `slidev` and `slidev build`. When the broken
 * global is detected we point `--localstorage-file` at a scratch file.
 * Same fix as react-native-course/scripts/node-compat.mjs.
 */
import { spawn } from 'node:child_process'
import { createRequire } from 'node:module'
import os from 'node:os'
import path from 'node:path'

const require = createRequire(import.meta.url)
const SLIDEV_BIN = require.resolve('@slidev/cli/bin/slidev.mjs')

function localStorageIsBroken() {
  if (typeof globalThis.localStorage === 'undefined') return false
  const emitWarning = process.emitWarning
  process.emitWarning = () => {}
  try {
    return typeof globalThis.localStorage.getItem !== 'function'
  } catch {
    return true
  } finally {
    process.emitWarning = emitWarning
  }
}

const env = { ...process.env }
if (localStorageIsBroken()) {
  const file = path.join(os.tmpdir(), 'ai-intro-localstorage')
  env.NODE_OPTIONS = `${env.NODE_OPTIONS ?? ''} --localstorage-file=${file}`.trim()
}

const child = spawn(process.execPath, [SLIDEV_BIN, ...process.argv.slice(2)], {
  stdio: 'inherit',
  env,
})
child.on('exit', code => process.exit(code ?? 0))
