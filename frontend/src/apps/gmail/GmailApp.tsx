import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function GmailApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Gmail"
      phaseNote="Phase 1 Placeholder"
      description="Simulated enterprise email client will be migrated into this isolated app window in Phase 2."
      windowId={windowId}
    />
  );
}
