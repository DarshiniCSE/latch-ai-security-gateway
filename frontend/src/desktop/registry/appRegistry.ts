import {
  CreditCard,
  Database,
  Globe,
  HardDrive,
  Mail,
  Settings,
  Shield,
} from "lucide-react";
import { BrowserApp } from "../../apps/browser/BrowserApp";
import { DatabaseApp } from "../../apps/database/DatabaseApp";
import { DriveApp } from "../../apps/drive/DriveApp";
import { GmailApp } from "../../apps/gmail/GmailApp";
import { PaymentsApp } from "../../apps/payments/PaymentsApp";
import { SecurityCenterApp } from "../../apps/security-center/SecurityCenterApp";
import { SettingsApp } from "../../apps/settings/SettingsApp";
import type { AppManifest, DesktopAppId } from "../types/desktop";

/**
 * Central Application Registry.
 * Replace any placeholder component with its real isolated application module
 * in later phases without modifying window management or desktop chrome.
 */
export const APP_REGISTRY: readonly AppManifest[] = [
  {
    id: "gmail",
    name: "Gmail",
    shortName: "Gmail",
    description: "Company email inbox & messaging",
    category: "Communication",
    accentColor: "#60a5fa",
    icon: Mail,
    component: GmailApp,
    defaultSize: { width: 820, height: 540 },
    minSize: { width: 480, height: 340 },
    allowMultiple: false,
  },
  {
    id: "drive",
    name: "Drive",
    shortName: "Drive",
    description: "Enterprise file storage & RBAC",
    category: "Storage",
    accentColor: "#38bdf8",
    icon: HardDrive,
    component: DriveApp,
    defaultSize: { width: 820, height: 540 },
    minSize: { width: 480, height: 340 },
    allowMultiple: false,
  },
  {
    id: "browser",
    name: "Browser",
    shortName: "Browser",
    description: "Controlled enterprise web browser",
    category: "Web",
    accentColor: "#818cf8",
    icon: Globe,
    component: BrowserApp,
    defaultSize: { width: 880, height: 560 },
    minSize: { width: 520, height: 360 },
    allowMultiple: false,
  },
  {
    id: "database",
    name: "Company Database",
    shortName: "Database",
    description: "CRM & restricted HR records",
    category: "Data",
    accentColor: "#34d399",
    icon: Database,
    component: DatabaseApp,
    defaultSize: { width: 840, height: 540 },
    minSize: { width: 500, height: 340 },
    allowMultiple: false,
  },
  {
    id: "payments",
    name: "Payments",
    shortName: "Payments",
    description: "Invoices, POs & payment approvals",
    category: "Finance",
    accentColor: "#fbbf24",
    icon: CreditCard,
    component: PaymentsApp,
    defaultSize: { width: 860, height: 550 },
    minSize: { width: 520, height: 360 },
    allowMultiple: false,
  },
  {
    id: "security-center",
    name: "Security Center",
    shortName: "Security",
    description: "LATCH AI Security Gateway console",
    category: "Security",
    accentColor: "#3b82f6",
    icon: Shield,
    component: SecurityCenterApp,
    defaultSize: { width: 960, height: 600 },
    minSize: { width: 600, height: 420 },
    allowMultiple: false,
  },
  {
    id: "settings",
    name: "Settings",
    shortName: "Settings",
    description: "Desktop & workspace preferences",
    category: "System",
    accentColor: "#94a3b8",
    icon: Settings,
    component: SettingsApp,
    defaultSize: { width: 680, height: 480 },
    minSize: { width: 440, height: 320 },
    allowMultiple: false,
  },
] as const;

export const APP_REGISTRY_MAP: Readonly<Record<DesktopAppId, AppManifest>> = APP_REGISTRY.reduce(
  (acc, manifest) => {
    acc[manifest.id] = manifest;
    return acc;
  },
  {} as Record<DesktopAppId, AppManifest>
);

export function getAppManifest(appId: DesktopAppId): AppManifest {
  return APP_REGISTRY_MAP[appId];
}
