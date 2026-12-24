import {
  Atom, BookOpen, BookText, Briefcase, Calculator, Coins, Dumbbell, FlaskConical, Globe,
  Heart, Landmark, Languages, Leaf, Monitor, Music, Palette, PenTool, Scale, ScrollText,
  Shield, Sigma, Sprout, Telescope, Triangle, Wrench,
} from 'lucide-react'

const ICONS = {
  matematika: Calculator, algebra: Sigma, geometriya: Triangle, fizika: Atom,
  astronomiya: Telescope, kimyo: FlaskConical, biologiya: Leaf, 'tabiiy-fanlar': Sprout,
  geografiya: Globe, informatika: Monitor, 'ona-tili': BookText, adabiyot: BookOpen,
  'ozbek-tili': Languages, 'rus-tili': Languages, 'qoraqalpoq-tili': Languages,
  'ingliz-tili': Languages, 'nemis-tili': Languages, 'fransuz-tili': Languages,
  tarix: Landmark, 'ozbekiston-tarixi': Landmark, 'jahon-tarixi': ScrollText,
  'davlat-va-huquq': Scale, iqtisod: Coins, tadbirkorlik: Briefcase, tarbiya: Heart,
  texnologiya: Wrench, chizmachilik: PenTool, 'tasviriy-sanat': Palette, musiqa: Music,
  'jismoniy-tarbiya': Dumbbell, chqbt: Shield,
}

const HUES = [172, 199, 221, 262, 291, 330, 12, 32, 84, 142]

export const iconFor = (slug) => ICONS[slug] ?? BookOpen

/** A stable colour per subject so cards are easy to recognise. */
export function hueFor(slug) {
  let sum = 0
  for (const ch of slug) sum = (sum * 31 + ch.charCodeAt(0)) % 997
  return HUES[sum % HUES.length]
}
