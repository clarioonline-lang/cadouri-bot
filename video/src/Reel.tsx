import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { linearTiming, TransitionSeries } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// ---------- stil (aceleasi culori ca pozele postarilor) ----------
const NEGRU = "#0b0806";
const VISINIU = "#611c15";
const SMARALD = "#183521";
const AURIU = "#dba666";
const AURIU_DESCHIS = "#f0c896";
const CREM = "#f3e6d4";
const GRI = "#b9a894";
const ROSU = "#c8372a";

const SERIF = "Playfair";
const SANS = "Inter";

loadFont({ family: SERIF, url: staticFile("PlayfairDisplay.ttf"), weight: "400 900" });
loadFont({ family: SANS, url: staticFile("Inter.ttf"), weight: "100 900" });

const textAuriu: React.CSSProperties = {
  fontVariantNumeric: "lining-nums",
  backgroundImage: `linear-gradient(180deg, ${AURIU_DESCHIS} 0%, ${AURIU} 60%, #b9823f 100%)`,
  WebkitBackgroundClip: "text",
  backgroundClip: "text",
  color: "transparent",
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const arc = Easing.bezier(0.16, 1, 0.3, 1);
const resort = Easing.spring({ damping: 12 });

// ---------- tipuri ----------
export type Produs = {
  nume: string;
  pret: number;
  pretVechi: number | null;
  reducere: number;
  poza: string;
};

export type ReelProps = {
  format: string;
  banner: string[];
  titlu: string[];
  subtitlu: string;
  produse: Produs[];
  muzica: string | null;
  culori?: string[] | null; // fundalul se schimba dupa persoana zilei (persoane.py)
  chat?: Chat | null; // carligul ca o conversatie pe telefon (Eugen, 12 dec.)
};

export type Chat = {
  nume: string; // cine scrie: „Mama”, „Șefu'”
  mesaje: { eu: boolean; text: string }[];
  poanta: string; // randul auriu de la final: „(minte. uite ce vrea)”
};

// ---------- durate (cadre la 30 fps) ----------
const CARLIG = 72;
const PRODUS = 96;
const GHICESTE = 165;
const FINAL = 78;
const TRANZITIE = 12;

// chat: fiecare mesaj primit are 14 cadre de „scrie...” inainte; dupa ultimul mesaj vine poanta
const PAS_CHAT = 26;
const SCRIE = 14;
const durataChat = (c: Chat) => 12 + c.mesaje.length * PAS_CHAT + c.mesaje.filter((m) => !m.eu).length * SCRIE + 56;

export const durataReel = (p: ReelProps) => {
  const carlig = p.chat ? durataChat(p.chat) : CARLIG;
  const scene = p.format === "ghiceste" ? [CARLIG, GHICESTE, FINAL] : [carlig, ...p.produse.map(() => PRODUS), FINAL];
  return scene.reduce((a, b) => a + b, 0) - (scene.length - 1) * TRANZITIE;
};

// ---------- fundal ----------
const Fundal: React.FC<{ c1?: string; c2?: string }> = ({ c1 = VISINIU, c2 = SMARALD }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: NEGRU, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          width: 1500,
          height: 1500,
          left: -700,
          top: -650,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${c1} 0%, ${c1}00 65%)`,
          translate: `${interpolate(frame, [0, 450], [0, 120])}px ${interpolate(frame, [0, 450], [0, 80])}px`,
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 1500,
          height: 1500,
          right: -700,
          bottom: -650,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${c2} 0%, ${c2}00 65%)`,
          translate: `${interpolate(frame, [0, 450], [0, -120])}px ${interpolate(frame, [0, 450], [0, -60])}px`,
        }}
      />
      <Scantei />
    </AbsoluteFill>
  );
};

// mici sclipiri aurii care urca incet, ca zapada inversa
const Scantei: React.FC = () => {
  const frame = useCurrentFrame();
  const puncte = Array.from({ length: 26 }, (_, i) => {
    const x = (i * 397) % 1080;
    const viteza = 0.6 + ((i * 7) % 10) / 10;
    const y = 1980 - ((frame * viteza * 2 + i * 173) % 2100);
    const marime = 3 + (i % 4) * 2;
    const op = 0.25 + 0.35 * Math.abs(Math.sin(frame / 18 + i));
    return { x, y, marime, op };
  });
  return (
    <>
      {puncte.map((p, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: p.x,
            top: p.y,
            width: p.marime,
            height: p.marime,
            borderRadius: "50%",
            backgroundColor: AURIU_DESCHIS,
            opacity: p.op,
            boxShadow: `0 0 ${p.marime * 3}px ${AURIU}`,
          }}
        />
      ))}
    </>
  );
};

// ---------- bucati ----------
const Banner: React.FC<{ randuri: string[] }> = ({ randuri }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        position: "absolute",
        top: 150,
        left: 80,
        right: 80,
        display: "flex",
        justifyContent: "center",
        translate: `0 ${interpolate(frame, [0, 14], [-220, 0], { ...clamp, easing: arc })}px`,
        opacity: interpolate(frame, [0, 10], [0, 1], clamp),
      }}
    >
      <div
        style={{
          backgroundColor: CREM,
          color: VISINIU,
          fontFamily: SANS,
          fontWeight: 800,
          fontSize: 50,
          lineHeight: 1.18,
          textAlign: "center",
          padding: "22px 46px",
          borderRadius: 26,
          boxShadow: "0 14px 40px rgba(0,0,0,.45)",
          rotate: "-1.5deg",
        }}
      >
        {randuri.map((r, i) => (
          <div key={i}>{r}</div>
        ))}
      </div>
    </div>
  );
};

const Cuvant: React.FC<{ text: string; de: number; stil: React.CSSProperties }> = ({ text, de, stil }) => {
  const frame = useCurrentFrame();
  return (
    <span
      style={{
        display: "inline-block",
        marginRight: "0.25em",
        fontVariantNumeric: "lining-nums",
        opacity: interpolate(frame, [de, de + 6], [0, 1], clamp),
        scale: interpolate(frame, [de, de + 16], [0.4, 1], { ...clamp, easing: resort, output: "perceptual-scale" }),
        translate: `0 ${interpolate(frame, [de, de + 16], [60, 0], { ...clamp, easing: arc })}px`,
        ...stil,
      }}
    >
      {text}
    </span>
  );
};

const ScenaCarlig: React.FC<{ p: ReelProps }> = ({ p }) => {
  const frame = useCurrentFrame();
  const cuvinte1 = p.titlu[0].split(" ");
  const cuvinte2 = p.titlu[1].split(" ");
  const sub = 10 + (cuvinte1.length + cuvinte2.length) * 5 + 8;
  return (
    <AbsoluteFill>
      <Banner randuri={p.banner} />
      <div
        style={{
          position: "absolute",
          top: 640,
          left: 70,
          right: 70,
          textAlign: "center",
          fontFamily: SERIF,
          fontWeight: 800,
          lineHeight: 1.02,
        }}
      >
        <div style={{ fontSize: 150 }}>
          {cuvinte1.map((c, i) => (
            <Cuvant key={i} text={c} de={10 + i * 5} stil={{ color: CREM }} />
          ))}
        </div>
        <div style={{ fontSize: 170, position: "relative", display: "inline-block" }}>
          {cuvinte2.map((c, i) => (
            <Cuvant key={i} text={c} de={10 + (cuvinte1.length + i) * 5} stil={textAuriu} />
          ))}
          <div
            style={{
              position: "absolute",
              left: 0,
              bottom: -18,
              height: 12,
              borderRadius: 6,
              backgroundColor: AURIU,
              width: `${interpolate(frame, [sub - 6, sub + 10], [0, 100], { ...clamp, easing: arc })}%`,
            }}
          />
        </div>
        <div
          style={{
            marginTop: 50,
            fontFamily: SANS,
            fontWeight: 500,
            fontSize: 54,
            color: CREM,
            opacity: interpolate(frame, [sub, sub + 10], [0, 1], clamp),
            translate: `0 ${interpolate(frame, [sub, sub + 14], [30, 0], { ...clamp, easing: arc })}px`,
          }}
        >
          {p.subtitlu}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Pret: React.FC<{ produs: Produs; de: number }> = ({ produs, de }) => {
  const frame = useCurrentFrame();
  const vechi = produs.pretVechi;
  const nou = vechi ? de + 14 : de;
  return (
    <div
      style={{
        position: "absolute",
        top: 1300,
        left: 80,
        right: 80,
        display: "flex",
        alignItems: "baseline",
        justifyContent: "center",
        gap: 44,
      }}
    >
      {vechi ? (
        <div
          style={{
            position: "relative",
            fontFamily: SANS,
            fontWeight: 600,
            fontSize: 66,
            color: GRI,
            opacity: interpolate(frame, [de, de + 6], [0, 1], clamp),
          }}
        >
          {vechi} lei
          <div
            style={{
              position: "absolute",
              left: -6,
              top: "52%",
              height: 7,
              borderRadius: 4,
              backgroundColor: ROSU,
              rotate: "-6deg",
              width: `${interpolate(frame, [de + 4, de + 12], [0, 108], { ...clamp, easing: arc })}%`,
            }}
          />
        </div>
      ) : null}
      <div
        style={{
          fontFamily: SERIF,
          fontWeight: 900,
          fontSize: 150,
          lineHeight: 1,
          ...textAuriu,
          opacity: interpolate(frame, [nou, nou + 4], [0, 1], clamp),
          scale: interpolate(frame, [nou, nou + 18], [2.2, 1], { ...clamp, easing: resort, output: "perceptual-scale" }),
        }}
      >
        {produs.pret} lei
      </div>
    </div>
  );
};

const Card: React.FC<{ produs: Produs; nr: number | null; reducereDe: number }> = ({ produs, nr, reducereDe }) => {
  const frame = useCurrentFrame();
  return (
    <>
      {nr ? (
        <div
          style={{
            position: "absolute",
            top: 128,
            left: 80,
            fontFamily: SERIF,
            fontWeight: 900,
            fontSize: 120,
            ...textAuriu,
            opacity: interpolate(frame, [0, 8], [0, 1], clamp),
            translate: `${interpolate(frame, [0, 14], [-120, 0], { ...clamp, easing: arc })}px 0`,
          }}
        >
          #{nr}
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          top: 290,
          left: 160,
          width: 760,
          height: 760,
          borderRadius: 48,
          overflow: "hidden",
          backgroundColor: "#ffffff",
          boxShadow: `0 30px 80px rgba(0,0,0,.6), 0 0 0 6px ${AURIU}`,
          scale: interpolate(frame, [0, 18], [0.6, 1], { ...clamp, easing: resort, output: "perceptual-scale" }),
          rotate: `${interpolate(frame, [0, 18], [-8, 0], { ...clamp, easing: arc })}deg`,
          opacity: interpolate(frame, [0, 6], [0, 1], clamp),
        }}
      >
        <Img
          src={staticFile(produs.poza)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "contain",
            scale: interpolate(frame, [0, 170], [1, 1.12], clamp),
          }}
        />
      </div>
      {produs.reducere ? (
        <div
          style={{
            position: "absolute",
            top: 230,
            left: 760,
            width: 210,
            height: 210,
            borderRadius: "50%",
            backgroundColor: ROSU,
            color: "#fff",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: SANS,
            fontWeight: 900,
            fontSize: 66,
            boxShadow: "0 12px 30px rgba(0,0,0,.5)",
            border: `5px solid ${CREM}`,
            opacity: interpolate(frame, [reducereDe, reducereDe + 4], [0, 1], clamp),
            scale: interpolate(frame, [reducereDe, reducereDe + 16], [0, 1], { ...clamp, easing: resort, output: "perceptual-scale" }),
            rotate: `${interpolate(frame, [reducereDe, reducereDe + 16], [-120, 12], { ...clamp, easing: arc })}deg`,
          }}
        >
          -{produs.reducere}%
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          top: 1100,
          left: 90,
          right: 90,
          textAlign: "center",
          fontFamily: SANS,
          fontWeight: 700,
          fontSize: 56,
          lineHeight: 1.18,
          color: CREM,
          display: "-webkit-box",
          WebkitLineClamp: 2,
          WebkitBoxOrient: "vertical",
          overflow: "hidden",
          opacity: interpolate(frame, [8, 16], [0, 1], clamp),
          translate: `0 ${interpolate(frame, [8, 20], [40, 0], { ...clamp, easing: arc })}px`,
        }}
      >
        {produs.nume}
      </div>
    </>
  );
};

// ---------- carligul ca o conversatie ----------
// Zona sigura: sus de la 230 px, jos pana la ~1400 px (dedesubt sunt descrierea si butoanele Instagram/TikTok),
// in dreapta 120 px liberi (iconitele TikTok). Text mare: 74 px in baloane, 88 px poanta. Fara emoji pe ecran.
const Puncte: React.FC<{ de: number }> = ({ de }) => {
  const frame = useCurrentFrame() - de;
  return (
    <div style={{ display: "flex", gap: 14, padding: "38px 46px" }}>
      {[0, 1, 2].map((i) => (
        <div
          key={i}
          style={{
            width: 22,
            height: 22,
            borderRadius: 11,
            backgroundColor: GRI,
            opacity: 0.4 + 0.6 * Math.abs(Math.sin((frame - i * 4) / 5)),
          }}
        />
      ))}
    </div>
  );
};

const ScenaChat: React.FC<{ c: Chat }> = ({ c }) => {
  const frame = useCurrentFrame();
  // momentul in care apare fiecare mesaj (cele primite au intai „scrie...”)
  let t = 12;
  const momente = c.mesaje.map((m) => {
    const scrie = m.eu ? null : t;
    if (!m.eu) t += SCRIE;
    const apare = t;
    t += PAS_CHAT;
    return { scrie, apare };
  });
  const poanta = t;
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          top: 290,
          left: 70,
          right: 120,
          display: "flex",
          alignItems: "center",
          gap: 30,
          paddingBottom: 26,
          borderBottom: `2px solid ${GRI}55`,
          opacity: interpolate(frame, [0, 8], [0, 1], clamp),
        }}
      >
        <div
          style={{
            width: 124,
            height: 124,
            borderRadius: 62,
            backgroundColor: AURIU,
            color: NEGRU,
            fontFamily: SANS,
            fontWeight: 800,
            fontSize: 62,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          {c.nume.replace(/^[^A-Za-zĂÂÎȘȚăâîșț]+/, "").charAt(0).toUpperCase()}
        </div>
        <div>
          <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 64, color: CREM, lineHeight: 1.1 }}>{c.nume}</div>
          <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 40, color: GRI }}>online</div>
        </div>
      </div>
      <div
        style={{
          position: "absolute",
          top: 520,
          left: 70,
          right: 120,
          display: "flex",
          flexDirection: "column",
          gap: 32,
        }}
      >
        {c.mesaje.map((m, i) => {
          const { scrie, apare } = momente[i];
          if (frame < (scrie ?? apare)) return null;
          const balon: React.CSSProperties = {
            alignSelf: m.eu ? "flex-end" : "flex-start",
            maxWidth: "86%",
            backgroundColor: m.eu ? AURIU : "#2a2a2a",
            color: m.eu ? NEGRU : "#ffffff",
            borderRadius: m.eu ? "40px 40px 10px 40px" : "40px 40px 40px 10px",
            fontFamily: SANS,
            fontWeight: 600,
            fontSize: 74,
            lineHeight: 1.2,
            transformOrigin: m.eu ? "bottom right" : "bottom left",
          };
          if (frame < apare) return <div key={i} style={balon}><Puncte de={scrie ?? 0} /></div>;
          return (
            <div
              key={i}
              style={{
                ...balon,
                padding: "30px 44px",
                scale: interpolate(frame, [apare, apare + 10], [0.6, 1], { ...clamp, easing: resort }),
                opacity: interpolate(frame, [apare, apare + 5], [0, 1], clamp),
              }}
            >
              {m.text}
            </div>
          );
        })}
        <div
          style={{
            marginTop: 40,
            textAlign: "center",
            fontFamily: SERIF,
            fontWeight: 800,
            fontSize: 88,
            lineHeight: 1.15,
            ...textAuriu,
            opacity: interpolate(frame, [poanta, poanta + 8], [0, 1], clamp),
            translate: `0 ${interpolate(frame, [poanta, poanta + 14], [40, 0], { ...clamp, easing: arc })}px`,
          }}
        >
          {c.poanta}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const ScenaProdus: React.FC<{ produs: Produs; nr: number }> = ({ produs, nr }) => (
  <AbsoluteFill>
    <Card produs={produs} nr={nr} reducereDe={44} />
    <Pret produs={produs} de={22} />
  </AbsoluteFill>
);

const Numaratoare: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill>
      {[3, 2, 1].map((n, i) => {
        const de = 34 + i * fps * 0.7;
        return (
          <div
            key={n}
            style={{
              position: "absolute",
              top: 1250,
              left: 0,
              right: 0,
              textAlign: "center",
              fontFamily: SERIF,
              fontWeight: 900,
              fontSize: 210,
              lineHeight: 1,
              color: CREM,
              opacity: interpolate(frame, [de, de + 3, de + 17, de + 21], [0, 1, 1, 0], clamp),
              scale: interpolate(frame, [de, de + 21], [1.6, 0.8], { ...clamp, output: "perceptual-scale" }),
            }}
          >
            {n}
          </div>
        );
      })}
      <div
        style={{
          position: "absolute",
          top: 1150,
          left: 0,
          right: 0,
          textAlign: "center",
          fontFamily: SANS,
          fontWeight: 800,
          fontSize: 60,
          color: AURIU_DESCHIS,
          opacity: interpolate(frame, [14, 22, 30, 34], [0, 1, 1, 0], clamp),
        }}
      >
        Cât crezi că costă?
      </div>
    </AbsoluteFill>
  );
};

const ScenaGhiceste: React.FC<{ produs: Produs }> = ({ produs }) => (
  <AbsoluteFill>
    <Card produs={produs} nr={null} reducereDe={112} />
    <Numaratoare />
    <Pret produs={produs} de={98} />
  </AbsoluteFill>
);

const ScenaFinal: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <div style={{ position: "absolute", top: 520, left: 80, right: 80, textAlign: "center" }}>
        <div style={{ fontFamily: SERIF, fontWeight: 800, fontSize: 130, lineHeight: 1.05 }}>
          <Cuvant text="Linkurile" de={0} stil={{ color: CREM }} />
          <br />
          <Cuvant text="sunt" de={5} stil={textAuriu} />
          <Cuvant text="în" de={10} stil={textAuriu} />
          <Cuvant text="bio" de={15} stil={textAuriu} />
        </div>
        <div
          style={{
            marginTop: 40,
            fontFamily: SANS,
            fontWeight: 300,
            fontSize: 140,
            color: AURIU,
            translate: `0 ${Math.sin(frame / 5) * 18}px`,
            opacity: interpolate(frame, [20, 28], [0, 1], clamp),
          }}
        >
          ↑
        </div>
        <div
          style={{
            marginTop: 30,
            display: "inline-block",
            fontFamily: SANS,
            fontWeight: 700,
            fontSize: 52,
            color: NEGRU,
            backgroundColor: AURIU,
            padding: "20px 44px",
            borderRadius: 999,
            opacity: interpolate(frame, [26, 34], [0, 1], clamp),
            scale: interpolate(frame, [26, 42], [0.7, 1], { ...clamp, easing: resort, output: "perceptual-scale" }),
          }}
        >
          cadouripebuget.online
        </div>
        <div
          style={{
            marginTop: 46,
            fontFamily: SANS,
            fontWeight: 500,
            fontSize: 46,
            color: CREM,
            opacity: interpolate(frame, [36, 46], [0, 1], clamp),
          }}
        >
          Salvează-l ca să nu-l pierzi
        </div>
      </div>
    </AbsoluteFill>
  );
};

const BaraProgres: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <div
      style={{
        position: "absolute",
        top: 0,
        left: 0,
        height: 10,
        backgroundColor: AURIU,
        width: `${interpolate(frame, [0, durationInFrames - 1], [0, 100], clamp)}%`,
      }}
    />
  );
};

// ---------- compozitia ----------
export const Reel: React.FC<ReelProps> = (p) => {
  const { fps, durationInFrames } = useVideoConfig();
  const t = linearTiming({ durationInFrames: TRANZITIE });
  const ghiceste = p.format === "ghiceste";
  // muzica e taiata la 9,6 s cu final lin: o pornim inca o data cu ~1 s inainte, ca sa se suprapuna
  const reluare = Math.round(8.6 * fps);
  return (
    <AbsoluteFill style={{ backgroundColor: NEGRU }}>
      <Fundal c1={p.culori?.[0]} c2={p.culori?.[1]} />
      <TransitionSeries>
        <TransitionSeries.Sequence name="Carlig" durationInFrames={p.chat ? durataChat(p.chat) : CARLIG}>
          {p.chat ? <ScenaChat c={p.chat} /> : <ScenaCarlig p={p} />}
        </TransitionSeries.Sequence>
        {ghiceste ? (
          <>
            <TransitionSeries.Transition presentation={fade()} timing={t} />
            <TransitionSeries.Sequence name="Ghiceste" durationInFrames={GHICESTE}>
              <ScenaGhiceste produs={p.produse[0]} />
            </TransitionSeries.Sequence>
          </>
        ) : (
          p.produse.map((produs, i) => (
            <React.Fragment key={i}>
              {i % 2 === 0 ? (
                <TransitionSeries.Transition presentation={slide({ direction: "from-right" })} timing={t} />
              ) : (
                <TransitionSeries.Transition presentation={wipe({ direction: "from-left" })} timing={t} />
              )}
              <TransitionSeries.Sequence name={`Produs ${i + 1}`} durationInFrames={PRODUS}>
                <ScenaProdus produs={produs} nr={i + 1} />
              </TransitionSeries.Sequence>
            </React.Fragment>
          ))
        )}
        <TransitionSeries.Transition presentation={fade()} timing={t} />
        <TransitionSeries.Sequence name="Final" durationInFrames={FINAL}>
          <ScenaFinal />
        </TransitionSeries.Sequence>
      </TransitionSeries>
      <BaraProgres />
      {p.muzica ? (
        <>
          <Audio src={staticFile(p.muzica)} />
          <Sequence from={reluare}>
            <Audio
              src={staticFile(p.muzica)}
              volume={(f) =>
                interpolate(f, [0, fps, durationInFrames - reluare - fps, durationInFrames - reluare], [0, 1, 1, 0], clamp)
              }
            />
          </Sequence>
        </>
      ) : null}
    </AbsoluteFill>
  );
};
