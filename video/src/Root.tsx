import { Composition } from "remotion";
import { durataReel, Reel, ReelProps } from "./Reel";
import exemplu from "./exemplu.json";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Reel"
      component={Reel}
      durationInFrames={360}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={exemplu as ReelProps}
      calculateMetadata={({ props }) => ({ durationInFrames: durataReel(props) })}
    />
  );
};
