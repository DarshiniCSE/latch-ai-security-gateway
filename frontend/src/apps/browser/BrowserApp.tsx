import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function BrowserApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Browser"
      phaseNote="Phase 1 Placeholder"
      description="Controlled enterprise web browser with domain allowlist and blocklist policies will be implemented in a later phase."
      windowId={windowId}
    />
  );
}
