import { useState, type ReactNode } from 'react'
import { Goals, Pick, usePart, useParts } from '../kit'
import type { LabProps } from '../registry'
import { COINS, readBack, strip, withLast, type Coin, type Place } from './model'

const DAY = strip(12), GONE = strip(8, 0), ONE = strip(8, 1)
const sum = (c: readonly number[]) => c.reduce((a, b) => a + b, 0)
const list = (c: readonly number[]) => new Intl.ListFormat('en-US').format(c.map(String))
const inCoins = (n: number) => `${n} ${n === 1 ? 'coin' : 'coins'}`
const CoinPic = ({ c }: { c: Coin }) => <span className={`coin-pic c${c}`}>{c}</span>
const Coins = ({ on, label, say }: { on(c: Coin): void; label: string; say?(c: Coin): string }) =>
  <div className="coin-row" role="group" aria-label={label}>{COINS.map((c) => <button key={c} type="button" className="button" onClick={() => on(c)}><span aria-hidden="true"><CoinPic c={c} /></span>{say ? say(c) : `Put down a ${c}`}</button>)}</div>

/** A strip of paper: above the amount, below it what Perla wrote. */
const Strip = ({ name, places, known, at, from, lasts, onPlace }: { name: string; places: readonly Place[]; known: number; at?: number; from?: readonly number[]; lasts?: boolean; onPlace?(i: number): void }) => (
  <ol className="paper" aria-label={name}>{places.map((p, i) => {
    const inside = <><span>{i}</span><b>{i <= known ? p.coins : i === at ? '?' : ' '}</b>{lasts && <small>{i <= known && p.last ? `last ${p.last}` : ' '}</small>}</>
    return <li key={i} className={`${i === at ? 'at' : ''}${from?.includes(i) ? ' from' : ''}`}>{onPlace ? <button type="button" onClick={() => onPlace(i)} aria-label={`Place ${i}: ${p.coins} coins${p.last ? `, last coin ${p.last}` : ''}`}>{inside}</button> : inside}</li>
  })}</ol>
)

function PayPart({ solved, next }: { solved(): void; next(): void }) {
  const [coins, setCoins] = useState<Coin[]>([]), [over, setOver] = useState<Coin | null>(null), left = 8 - sum(coins)
  const put = (c: Coin) => { if (!left) return; if (c > left) { setOver(c); return } setOver(null); const all = [...coins, c]; setCoins(all); if (sum(all) === 8 && all.length === 2) solved() }
  const enno = coins.length === 3 && coins.includes(6)
  return (
    <>
      <div className="counter-top"><span>{coins.map((c, i) => <CoinPic key={i} c={c} />)}</span><b>{left ? `${left} still missing` : `8, with ${inCoins(coins.length)}`}</b></div>
      <Coins on={put} label="Coins" />
      <p className={`verdict-box ${left ? '' : coins.length === 2 ? 'ok' : 'bad'}`} role="status">{!left ? coins.length === 2 ? <><b>4 and 4: two coins, like Perla.</b> The largest coin looks like the best start, and here it leads to a worse end. How does she know? “I looked it up,” she says.</>
        : <><b>{inCoins(coins.length)}.{enno && ' That’s what Enno does.'}</b> {enno ? 'He takes the largest coin that fits, and then the next one. That’s right for most amounts, and wrong for 8.' : ''} It can be done with fewer. Take them back and try once more.</>
        : over ? <><b>A {over} is too much.</b> Only {left} {left === 1 ? 'is' : 'are'} missing.</> : <><b>A customer gets 8 back.</b> The island has three coins: 1, 4 and 6. Give as few coins as you can, because Perla has to carry every one of them to the stall.</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setCoins([]); setOver(null) }} aria-disabled={!coins.length}>Take them back</button>{!left && coins.length === 2 && <button type="button" className="button" onClick={next}>Next: Perla’s strip</button>}</div>
    </>
  )
}

function FillPart({ solved, next }: { solved(): void; next(): void }) {
  const [at, setAt] = useState(8), [says, setSays] = useState<ReactNode>(null), [bad, setBad] = useState(false), done = at > 10
  const go = (c: Coin) => {
    const n = withLast(DAY, at, c), best = DAY[at].coins
    if (n > best) { setBad(true); setSays(<><b>With a {c} as the last coin it’s {n}.</b> Under {at - c} stands {DAY[at - c].coins}, and one more makes {n}. Another coin does better. Look under all three places with a frame.</>); return }
    setBad(false); setAt(at + 1); if (at === 10) solved()
    const also = COINS.find((x) => x !== c && x <= at && withLast(DAY, at, x) === n)
    setSays(<><b>{at} takes {inCoins(n)}.</b> Under {at - c} stands {DAY[at - c].coins}, and the {c} makes {n}. {also && `A ${also} as the last coin makes ${n} too, and Perla may note either. `}Nobody had to think about how {at - c} is paid. That was settled before.</>)
  }
  return (
    <>
      <Strip name="Perla’s strip" places={DAY} known={at - 1} at={done ? undefined : at} from={done ? [] : COINS.map((c) => at - c)} />
      {!done && <Coins on={go} label={`Last coin for ${at}`} say={(c) => `The last is a ${c}: ${at - c} before it`} />}
      <p className={`verdict-box ${done ? 'ok' : bad ? 'bad' : ''}`} role="status">{done ? <>{says} <b>Three looks to the left for each place, one number written.</b> The whole strip up to 30 took Perla 82 looks. Trying out every way for the 30 alone would be more than forty thousand.</>
        : <>{says ?? <><b>Under each amount stands how many coins it takes at best.</b> Perla filled the strip from the left.</>} {!bad && <>Now the {at}: <b>which coin could be the last one she puts down?</b> Choose the one that needs the fewest coins in all.</>}</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setAt(8); setSays(null); setBad(false) }} aria-disabled={at === 8 && !says}>Start again</button>{done && <button type="button" className="button" onClick={next}>Next: which coins?</button>}</div>
    </>
  )
}

function BackPart({ solved, next }: { solved(): void; next(): void }) {
  const [path, setPath] = useState([10]), [wrong, setWrong] = useState<number | null>(null), at = path.at(-1)!, last = DAY[at].last, coins = readBack(DAY, 10).slice(0, path.length - 1)
  const go = (i: number) => { if (!last || i === at) return; if (i !== at - last) { setWrong(i); return } setWrong(null); setPath([...path, i]); if (!i) solved() }
  return (
    <>
      <div className="counter-top"><span>{coins.map((c, i) => <CoinPic key={i} c={c} />)}</span><b>{at ? `${at} still missing` : `10, with ${inCoins(coins.length)}`}</b></div>
      <Strip name="Perla’s strip with the last coins" places={DAY} known={12} at={at} from={path.slice(0, -1)} lasts onPlace={go} />
      <p className={`verdict-box ${!at ? 'ok' : wrong !== null ? 'bad' : ''}`} role="status">{!at ? <><b>{list(coins)}: two coins, as the strip said.</b> It’s filled from left to right and read from right to left. One coin noted under each place is enough to find them all.</>
        : wrong !== null ? <><b>Not place {wrong}.</b> Under {at} stands “last {last}”. So a {last} goes on the counter, and you go {last} {last === 1 ? 'place' : 'places'} to the left.</>
          : <><b>{at === 10 ? 'A customer gets 10 back, and wants coins, not a number.' : `One coin lies there, and ${at} are missing.`}</b> So Perla has also written down the last coin of each place. Under {at} stands “last {last}”. Put it down: which place do you look at next? Tap it.</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setPath([10]); setWrong(null) }} aria-disabled={path.length === 1 && wrong === null}>Start again</button>{!at && <button type="button" className="button" onClick={next}>Next: noon</button>}</div>
    </>
  )
}

type Memory = 'people' | 'four' | 'rest'
function NoonPart({ solved }: { solved(): void }) {
  const [memory, setMemory] = useState<Memory | null>(null), [coin, setCoin] = useState<Coin | null>(null), right = coin !== null && coin !== 4
  return (
    <>
      <div className="counter-top"><span>{memory !== 'four' && readBack(DAY, 8).map((c, i) => <CoinPic key={i} c={c} />)}{right && [6, 1, 1].map((c, i) => <CoinPic key={i} c={c as Coin} />)}</span><b>{right ? '8, with 3 coins' : memory === 'four' ? '8 still missing' : 'The strip says: 4 and 4'}</b></div>
      {memory !== 'four' ? <><p className="kids-ask"><b>What does the strip have to remember, besides how much is missing?</b></p>
        <div className="hero-row flat">{([['people', 'How many customers there were'], ['four', 'Whether the 4 is still there'], ['rest', 'How many 1s and 6s there are']] as const).map(([id, name]) => <button key={id} type="button" className="button" aria-pressed={memory === id} onClick={() => setMemory(id)}>{name}</button>)}</div></>
        : <>
          <p className="paper-name">The 4 is gone</p><Strip name="The strip for the time when the 4 is gone" places={GONE} known={8} from={coin === 4 ? [4] : []} />
          <p className="paper-name">One 4 is in the till</p><Strip name="The strip for the time when one 4 is in the till" places={ONE} known={right ? 8 : 7} at={8} from={coin === 1 ? [7] : coin === 6 ? [2] : []} />
          {!right && <Coins on={(c) => { setCoin(c); if (c !== 4) solved() }} label="Last coin for 8" say={(c) => `The last is a ${c}: ${8 - c} before it`} />}</>}
      <p className={`verdict-box ${right ? 'ok' : (memory && memory !== 'four') || coin === 4 ? 'bad' : ''}`} role="status">{right ? <><b>6, 1 and 1: three coins.</b> That’s Enno’s answer from the morning, and this time it’s right. The strips weren’t the hard part. Hard is to say what still matters for the rest: that, and nothing more.</>
        : coin === 4 ? <><b>With the 4 as the last coin it’s five.</b> The 4 is used now, so the other 4 come from the upper strip, and there they take four coins of 1. Another coin does better.</>
          : memory === 'four' ? <><b>Now Perla has two strips.</b> Whoever uses the 4 changes to the upper one, because then it’s gone. There’s still one 4 in the till. Which coin could be the last one for 8, with the fewest coins in all?</>
            : memory === 'people' ? <><b>That changes nothing for the next customer.</b> Two tills with the same coins give the same answer, however many people were there. What was different at noon?</>
              : memory === 'rest' ? <><b>There’s plenty of both, so they never decide.</b> For each number more that she remembers she needs more strips, and soon they fill the whole market. What ran out?</>
                : <><b>It’s noon. There’s plenty of 1s and 6s in the till, but only one single 4.</b> A customer gets 8 back. The strip sends Perla from 8 to 4, and there it says “one coin, a 4”. It doesn’t know that she has just given the only one away. Every number on it is right, and the answer is wrong.</>}</p>
      <div className="hero-row flat"><button type="button" className="button" onClick={() => { setMemory(null); setCoin(null) }} aria-disabled={!memory}>Start again</button></div>
    </>
  )
}

export default function CoinsOfOneFourAndSix({ onSolved }: LabProps) {
  const { box, part, setPart, next } = usePart<'pay' | 'fill' | 'back' | 'noon'>('pay')
  const [done, tick] = useParts(4, () => onSolved('A large question became many small ones, and each was answered once. That’s dynamic programming. It works only if every place knows all that still matters. If it forgets something, the answers are wrong, and nothing on them shows it.'))
  return (
    <div className="coins" ref={box}>
      <p className="note">Perla sells peaches at the market, and all day she gives change. Enno helps her.</p>
      <Goals parts={[
        [done[0], 'Give 8 back with as few coins as possible.'],
        [done[1], 'Fill the next three places of Perla’s strip.'],
        [done[2], 'Read from the strip which coins make 10.'],
        [done[3], 'At noon the strip is wrong. Find out what it has to remember, and pay the 8.'],
      ]} />
      <Pick label="What you do" value={part} options={[['pay', 'Give change'], ['fill', 'Fill the strip'], ['back', 'Read it back'], ['noon', 'Noon']]} onChange={setPart} />
      {part === 'pay' ? <PayPart solved={() => tick(0)} next={() => next('fill')} /> : part === 'fill' ? <FillPart solved={() => tick(1)} next={() => next('back')} /> : part === 'back' ? <BackPart solved={() => tick(2)} next={() => next('noon')} /> : <NoonPart solved={() => tick(3)} />}
    </div>
  )
}
