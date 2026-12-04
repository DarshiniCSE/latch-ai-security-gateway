import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function DatabaseApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Company Database"
      phaseNote="Phase 1 Placeholder"
      description="Simulated company records explorer (CRM & RBAC-protected HR tables) will be implemented in a later phase."
      windowId={windowId}
    />
  );
}
