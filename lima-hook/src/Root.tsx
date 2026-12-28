import React from "react"; import { Composition } from "remotion"; import { KAIT } from "./Kait";
export const Root = () => <>{KAIT.map((k) => <Composition key={k.id} id={k.id} component={k.C} durationInFrames={k.dur} fps={30} width={1080} height={1920} />)}</>;
