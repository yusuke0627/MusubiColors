import type { EngineInterface, Register, ThemeBackdropGlass } from 'claude-code'

import { meltyPinkMilkSvg, meltyPinkSvg } from './scenes'

const PLUGIN = 'melty-pink'
const COMMAND = 'melty-pink'
const STORE_KEY = 'melty-pink:variant'

type VariantId = 'melty-pink' | 'melty-pink-milk'

type Variant = {
  id: VariantId
  title: string
  glass: ThemeBackdropGlass
  scene: () => string
}

const VARIANTS: Record<VariantId, Variant> = {
  'melty-pink': {
    id: 'melty-pink',
    title: 'Melty Pink',
    glass: { blur: 16, tint: '#f8e6f0', opacity: 0.56 },
    scene: meltyPinkSvg,
  },
  'melty-pink-milk': {
    id: 'melty-pink-milk',
    title: 'Melty Pink Milk',
    glass: { blur: 18, tint: '#fdf5f9', opacity: 0.68 },
    scene: meltyPinkMilkSvg,
  },
}

type BackdropAnswer = { isDrawn: boolean }

type AnyEngine = {
  theme?: {
    set(args: unknown): Promise<BackdropAnswer>
    clear(): Promise<unknown>
  }
  ui: {
    toast: EngineInterface['ui']['toast']
    backdrop?(args: { id: string; glass: ThemeBackdropGlass } | undefined): Promise<BackdropAnswer>
  }
}

function isNotThisEnginesWay(error: unknown, member?: string): boolean {
  return (
    error instanceof TypeError ||
    (error instanceof Error &&
      (error.message.includes('does not know the attribute') ||
        (member !== undefined && error.message.includes(member))))
  )
}

async function applyVariant($: AnyEngine, variant: Variant): Promise<BackdropAnswer> {
  try {
    const shape = {
      backdrop: { scene: variant.id, id: variant.id, glass: variant.glass },
      overrideColorScheme: 'light' as const,
    }
    // @ts-expect-error An older engine may lack $.theme.set.
    return await $.theme.set(shape)
  } catch (error) {
    if (!isNotThisEnginesWay(error, 'overrideColorScheme')) throw error
  }

  try {
    // @ts-expect-error Fallback for engines that nest colorScheme inside backdrop.
    return await $.theme.set({
      backdrop: { id: variant.id, glass: variant.glass, colorScheme: 'light' as const },
    })
  } catch (error) {
    if (!isNotThisEnginesWay(error)) throw error
  }

  try {
    // @ts-expect-error Fallback for legacy $.ui.backdrop API.
    return await $.ui.backdrop({ id: variant.id, glass: variant.glass })
  } catch (error) {
    if (!isNotThisEnginesWay(error)) throw error
  }

  return { isDrawn: false }
}

async function clearTheme($: AnyEngine): Promise<void> {
  try {
    // @ts-expect-error An older engine may lack $.theme.clear.
    await $.theme.clear()
    return
  } catch (error) {
    if (!isNotThisEnginesWay(error)) throw error
  }

  try {
    // @ts-expect-error Fallback for legacy $.ui.backdrop API.
    await $.ui.backdrop(undefined)
  } catch (error) {
    if (!isNotThisEnginesWay(error)) throw error
  }
}

function sceneNameOf(props: { scene?: unknown; id?: unknown }): string | undefined {
  if (typeof props.scene === 'string') return props.scene
  return typeof props.id === 'string' ? props.id : undefined
}

async function readSavedChoice($: EngineInterface): Promise<VariantId | 'off'> {
  try {
    const saved = await $.store.get(STORE_KEY)
    if (saved === 'off' || saved === 'melty-pink' || saved === 'melty-pink-milk') {
      return saved
    }
  } catch {
    // Default to melty-pink when store is unavailable.
  }
  return 'melty-pink'
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    try {
      await $.command.register({
        name: COMMAND,
        description: 'Apply Melty Pink theme. Options: default, milk, off, status.',
      })
    } catch {
      // Continue applying the theme even if command registration is unavailable.
    }

    const saved = await readSavedChoice($)
    if (saved !== 'off') {
      try {
        await applyVariant($, VARIANTS[saved])
      } catch {
        // Never block session startup if backdrop rendering fails.
      }
    }

    return next(e)
  })

  on('command.run', { command: COMMAND }, async ($, e) => {
    const arg = e.args.trim().toLowerCase()

    if (arg === 'status') {
      const current = await readSavedChoice($)
      return {
        text:
          current === 'off'
            ? 'Melty Pink is currently off. Run /melty-pink or /melty-pink milk to enable.'
            : `Active variant: ${VARIANTS[current].title} (${current}).`,
      }
    }

    if (arg === 'off') {
      await $.store.set(STORE_KEY, 'off')
      await clearTheme($)
      return { text: 'Melty Pink theme cleared.' }
    }

    let target: VariantId | undefined
    if (arg === '' || arg === 'default' || arg === 'melty-pink' || arg === 'on') {
      target = 'melty-pink'
    } else if (arg === 'milk' || arg === 'melty-pink-milk') {
      target = 'melty-pink-milk'
    }

    if (target === undefined) {
      return {
        text: 'Usage: /melty-pink [default | milk | off | status]',
      }
    }

    const variant = VARIANTS[target]
    await $.store.set(STORE_KEY, target)
    const answer = await applyVariant($, variant)

    return {
      text:
        answer.isDrawn === false
          ? `${variant.title} saved. (If no backdrop shows, open a Claude Desktop Code session that supports themes.)`
          : `${variant.title} applied.`,
    }
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.props.plugin !== PLUGIN || e.surface !== 'desktop') {
      return next(e)
    }

    const name = sceneNameOf(e.props)
    if (name !== 'melty-pink' && name !== 'melty-pink-milk') {
      return next(e)
    }

    const variant = VARIANTS[name]
    const { Svg } = $.ui.resolve(e)

    return <Svg isInteractive alt={`${variant.title} pastel pink aura backdrop`} source={variant.scene()} />
  })
}
