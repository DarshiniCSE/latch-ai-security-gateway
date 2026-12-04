import { AppPlaceholderView } from "../../shared/components/AppPlaceholderView";

export function PaymentsApp({ windowId }: { windowId: string }) {
  return (
    <AppPlaceholderView
      name="Payments"
      phaseNote="Phase 1 Placeholder"
      description="Simulated vendor payments, purchase orders, and invoice lifecycle app will be migrated here in Phase 2."
      windowId={windowId}
    />
  );
}
