import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function SettingsApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Settings"
      phaseNote="Phase 1 Placeholder"
      description="Desktop preferences, workspace configuration, and active tenant session settings will be implemented in a later phase."
      windowId={windowId}
    />
  );
}
