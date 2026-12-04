import { useEffect, useState } from "react";
import { LayoutGrid, Layers } from "lucide-react";
import { useWindowManager } from "../context/WindowManagerContext";
import { getAppManifest } from "../registry/appRegistry";
import { DESKTOP_LAYOUT, DESKTOP_Z_INDEX } from "../types/desktop";

interface TaskbarProps {
  onSwitchToClassic: () => void;
}

export function Taskbar({ onSwitchToClassic }: TaskbarProps) {
  const {
    windows,
    focusedWindowId,
    isLauncherOpen,
    toggleLauncher,
    focusWindow,
    minimizeWindow,
  } = useWindowManager();

  const [clock, setClock] = useState(() =>
    new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })
  );

  useEffect(() => {
    const id = window.setInterval(() => {
      setClock(new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }));
    }, 15000);
    return () => window.clearInterval(id);
  }, []);

  return (
    <footer
      className="desktop-taskbar"
      style={{ height: DESKTOP_LAYOUT.TASKBAR_HEIGHT, zIndex: DESKTOP_Z_INDEX.TASKBAR }}
      aria-label="Desktop taskbar"
    >
      <div className="taskbar-left">
        <button
          type="button"
          className={`taskbar-launcher-btn ${isLauncherOpen ? "active" : ""}`}
          onClick={(e) => {
            e.stopPropagation();
            toggleLauncher();
          }}
          aria-expanded={isLauncherOpen}
          aria-label="Open application launcher"
        >
          <LayoutGrid size={16} />
          <span>LATCH</span>
        </button>
      </div>

      <div className="taskbar-windows" role="list">
        {windows.map((win) => {
          const manifest = getAppManifest(win.appId);
          const Icon = manifest.icon;
          const isFocused = focusedWindowId === win.windowId && !win.isMinimized;

          return (
            <button
              key={win.windowId}
              type="button"
              role="listitem"
              className={`taskbar-window-btn ${isFocused ? "focused" : ""} ${win.isMinimized ? "minimized" : ""}`}
              onClick={(e) => {
                e.stopPropagation();
                if (isFocused) {
                  minimizeWindow(win.windowId);
                } else {
                  focusWindow(win.windowId);
                }
              }}
              title={win.isMinimized ? `Restore ${win.title}` : win.title}
            >
              <span className="taskbar-window-icon" style={{ color: manifest.accentColor }}>
                <Icon size={15} />
              </span>
              <span className="taskbar-window-label">{manifest.shortName}</span>
            </button>
          );
        })}
      </div>

      <div className="taskbar-right">
        <button
          type="button"
          className="taskbar-classic-btn"
          onClick={(e) => {
            e.stopPropagation();
            onSwitchToClassic();
          }}
          title="Open existing Phase 0 LATCH Gateway & Simulated Apps workspace"
        >
          <Layers size={14} />
          <span>Classic Workspace</span>
        </button>
        <span className="taskbar-clock mono">{clock}</span>
      </div>
    </footer>
  );
}
