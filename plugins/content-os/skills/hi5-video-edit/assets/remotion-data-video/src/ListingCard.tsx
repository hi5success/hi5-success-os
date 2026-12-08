import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { look } from "./look";

// Facts only from the member's listing data. Photos go in public/ (photo is a path inside public/).
export type ListingProps = {
  status: string; price: number; address: string; beds: number; baths: number; sqft: number;
  photo?: string; agent: string; disclosure: string;
};
export const LISTING_SECONDS = 8;

export const ListingCard: React.FC<ListingProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const zoom = interpolate(frame, [0, durationInFrames], [1, 1.08]);
  const card = spring({ frame: frame - 12, fps, config: { damping: 200 } });
  return (
    <AbsoluteFill style={{ background: look.brand }}>
      {p.photo && (
        <Img src={staticFile(p.photo)} style={{ width: "100%", height: "62%", objectFit: "cover", transform: `scale(${zoom})` }} />
      )}
      <div style={{ position: "absolute", top: 70, left: 60, padding: "16px 34px", background: look.accent,
                    borderRadius: 14, font: `800 52px ${look.fontHead}`, color: look.brand }}>{p.status}</div>
      <div style={{ position: "absolute", left: 60, right: 60, bottom: 260, opacity: card,
                    transform: `translateY(${(1 - card) * 60}px)` }}>
        <div style={{ font: `800 120px ${look.fontHead}`, color: look.text }}>${p.price.toLocaleString("en-US")}</div>
        <div style={{ font: `700 56px ${look.fontBody}`, color: look.accent, marginTop: 10 }}>
          {p.beds} bd | {p.baths} ba | {p.sqft.toLocaleString("en-US")} sq ft
        </div>
        <div style={{ font: `500 48px ${look.fontBody}`, color: look.text, marginTop: 18 }}>{p.address}</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, bottom: 70, font: `500 30px ${look.fontBody}`, color: look.muted }}>
        {p.agent}. {p.disclosure}
      </div>
    </AbsoluteFill>
  );
};
