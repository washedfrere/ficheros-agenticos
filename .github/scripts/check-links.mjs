import { existsSync } from 'node:fs'
import { readdir, readFile } from 'node:fs/promises'
import path from 'node:path'
import process from 'node:process'

const RAIZ = process.cwd()
const IGNORADOS = new Set(['.git', 'node_modules', 'sistema-visual-normalizado'])

async function* recorrer(directorio) {
  const entradas = await readdir(directorio, { withFileTypes: true })

  for (const entrada of entradas) {
    if (entrada.name.startsWith('.')) continue

    const completa = path.join(directorio, entrada.name)

    if (entrada.isDirectory()) {
      if (IGNORADOS.has(entrada.name)) continue
      yield* recorrer(completa)
    } else if (entrada.isFile() && entrada.name.endsWith('.md')) {
      yield completa
    }
  }
}

function sinBloquesDeCodigo(texto) {
  const lineas = texto.split('\n')
  const limpias = []
  let dentro = false

  for (const linea of lineas) {
    if (/^\s*(```|~~~)/.test(linea)) {
      dentro = !dentro
      limpias.push('')
      continue
    }

    limpias.push(dentro ? '' : linea)
  }

  return limpias.join('\n')
}

function enlacesDe(texto) {
  const enlaces = []
  const patron = /!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g

  for (const coincidencia of texto.matchAll(patron)) {
    enlaces.push(coincidencia[1])
  }

  return enlaces
}

function esExterno(destino) {
  return /^(https?:|mailto:|tel:|#)/.test(destino)
}

const errores = []
let revisados = 0

for await (const fichero of recorrer(RAIZ)) {
  const contenido = await readFile(fichero, 'utf8')
  const enlaces = enlacesDe(sinBloquesDeCodigo(contenido))

  for (const enlace of enlaces) {
    if (esExterno(enlace)) continue

    const destino = decodeURIComponent(enlace.split('#')[0].replace(/^<|>$/g, ''))
    if (!destino) continue

    revisados += 1
    const absoluto = path.resolve(path.dirname(fichero), destino)

    if (!existsSync(absoluto)) {
      errores.push(`${path.relative(RAIZ, fichero)} → ${enlace}`)
    }
  }
}

if (errores.length > 0) {
  console.error(`Enlaces rotos (${errores.length}):`)
  for (const error of errores) console.error(`  - ${error}`)
  process.exit(1)
}

console.log(`Enlaces locales revisados: ${revisados}. Sin rotos.`)
