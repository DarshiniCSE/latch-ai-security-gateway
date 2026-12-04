import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function DriveApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Drive"
      phaseNote="Phase 1 Placeholder"
      description="Simulated company file storage with backend RBAC enforcement will be migrated here in Phase 2."
      windowId={windowId}
    />
  );
}
