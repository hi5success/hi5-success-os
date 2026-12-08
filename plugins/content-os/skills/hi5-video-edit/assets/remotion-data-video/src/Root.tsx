import React from "react";
import { Composition } from "remotion";
import { MarketReport, MarketProps, marketLength, FPS } from "./MarketReport";
import { ListingCard, ListingProps, LISTING_SECONDS } from "./ListingCard";
import demoMarket from "./demo-market.json";
import demoListing from "./demo-listing.json";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="MarketReport"
      component={MarketReport}
      fps={FPS}
      width={1920}
      height={1080}
      durationInFrames={marketLength(demoMarket as MarketProps)}
      defaultProps={demoMarket as MarketProps}
      calculateMetadata={({ props }) => ({ durationInFrames: marketLength(props) })}
    />
    <Composition
      id="ListingCard"
      component={ListingCard}
      fps={FPS}
      width={1080}
      height={1920}
      durationInFrames={LISTING_SECONDS * FPS}
      defaultProps={{ ...(demoListing as ListingProps), photo: undefined }}
    />
  </>
);
