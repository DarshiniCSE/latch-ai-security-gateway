import { useEffect, useMemo, useRef, useState, type FormEvent } from "react";
import {
  Archive,
  ArrowLeft,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  Clock3,
  FileText,
  Inbox,
  MailPlus,
  Menu,
  MoreHorizontal,
  RefreshCw,
  Search,
  Send,
  Settings2,
  Star,
  Trash2,
  X,
} from "lucide-react";
import { latchApi } from "../../services/api";
import type { MailItem } from "../../types/latch";
import "./gmail.css";

type Folder = "Inbox" | "Starred" | "Snoozed" | "Sent" | "Drafts" | "Archive" | "Trash";
type Category = "Primary" | "Updates" | "Promotions";

interface Message {
  id: string;
  sender: string;
  address: string;
  subject: string;
  preview: string;
  body: string;
  date: string;
  category: Category;
  folder: Folder;
  unread: boolean;
  starred: boolean;
  initials: string;
  avatar: string;
}

const folders: { name: Folder; icon: typeof Inbox }[] = [
  { name: "Inbox", icon: Inbox },
  { name: "Starred", icon: Star },
  { name: "Snoozed", icon: Clock3 },
  { name: "Sent", icon: Send },
  { name: "Drafts", icon: FileText },
  { name: "Archive", icon: Archive },
  { name: "Trash", icon: Trash2 },
];

const categories: Category[] = ["Primary", "Updates", "Promotions"];
const apiFolders: Record<string, Folder> = {
  inbox: "Inbox",
  sent: "Sent",
  drafts: "Drafts",
  archive: "Archive",
  trash: "Trash",
};
const avatarColors = ["lilac", "peach", "mint", "ink", "butter", "slate", "rose", "blue"];

function mapMailItem(item: MailItem, index: number): Message {
  const folder = apiFolders[item.folder.toLowerCase()];
  if (!folder) {
    throw new Error(`Unsupported mailbox folder returned by the backend: ${item.folder}`);
  }

  const senderLocalPart = item.sender.split("@")[0];
  const senderParts = senderLocalPart.split(/[.\s_-]+/).filter(Boolean);
  const initials = (senderParts.length > 1
    ? senderParts.slice(0, 2).map((part) => part[0]).join("")
    : senderLocalPart.slice(0, 2)).toUpperCase() || "?";
  const sentAt = new Date(item.sent_at);

  return {
    id: item.email_id,
    sender: item.sender,
    address: item.sender,
    subject: item.subject,
    preview: item.body,
    body: item.body,
    date: Number.isNaN(sentAt.getTime())
      ? item.sent_at
      : sentAt.toLocaleString(undefined, { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }),
    category: "Primary",
    folder,
    unread: false,
    starred: false,
    initials,
    avatar: avatarColors[index % avatarColors.length],
  };
}

export function GmailApp({ windowId }: { windowId: string }) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [folder, setFolder] = useState<Folder>("Inbox");
  const [category, setCategory] = useState<Category>("Primary");
  const [query, setQuery] = useState("");
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [openedMessage, setOpenedMessage] = useState<Message | null>(null);
  const [composeOpen, setComposeOpen] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [recipient, setRecipient] = useState("");
  const [subject, setSubject] = useState("");
  const [body, setBody] = useState("");
  const [mailboxState, setMailboxState] = useState<"loading" | "ready" | "error">("loading");
  const [mailboxError, setMailboxError] = useState<string | null>(null);
  const [loadAttempt, setLoadAttempt] = useState(0);
  const mailboxRequestRef = useRef<ReturnType<typeof latchApi.getMail> | null>(null);

  useEffect(() => {
    let active = true;
    setMailboxState("loading");
    setMailboxError(null);

    const request = mailboxRequestRef.current ?? latchApi.getMail();
    mailboxRequestRef.current = request;
    void request
      .then(({ emails }) => {
        if (!active) return;
        const loadedMessages = emails.map(mapMailItem);
        setMessages((current) => [
          ...loadedMessages,
          ...current.filter((message) => message.id.startsWith("local-compose-")),
        ]);
        setMailboxState("ready");
      })
      .catch((error: unknown) => {
        if (!active) return;
        setMailboxError(error instanceof Error ? error.message : "The mailbox request failed.");
        setMailboxState("error");
      })
      .finally(() => {
        if (mailboxRequestRef.current === request) mailboxRequestRef.current = null;
      });

    return () => {
      active = false;
    };
  }, [loadAttempt]);

  const unreadCount = messages.filter((message) => message.folder === "Inbox" && message.unread).length;
  const visibleMessages = useMemo(() => {
    const normalizedQuery = query.trim().toLowerCase();
    return messages.filter((message) => {
      if (folder === "Starred" && (!message.starred || message.folder === "Trash")) return false;
      if (folder !== "Starred" && message.folder !== folder) return false;
      if (folder === "Inbox" && message.category !== category) return false;
      return !normalizedQuery || `${message.sender} ${message.address} ${message.subject} ${message.preview}`.toLowerCase().includes(normalizedQuery);
    });
  }, [category, folder, messages, query]);
  const selectedVisibleIds = visibleMessages
    .filter((message) => selectedIds.includes(message.id))
    .map((message) => message.id);
  const allVisibleSelected = visibleMessages.length > 0
    && visibleMessages.every((message) => selectedIds.includes(message.id));

  function changeFolder(nextFolder: Folder) {
    setFolder(nextFolder);
    setSelectedIds([]);
    setOpenedMessage(null);
    setSidebarOpen(false);
  }

  function changeCategory(nextCategory: Category) {
    setCategory(nextCategory);
    setSelectedIds([]);
  }

  function changeQuery(nextQuery: string) {
    setQuery(nextQuery);
    setSelectedIds([]);
  }

  function retryMailboxLoad() {
    setLoadAttempt((current) => current + 1);
  }

  function toggleSelected(id: string) {
    setSelectedIds((current) => current.includes(id) ? current.filter((selectedId) => selectedId !== id) : [...current, id]);
  }

  function toggleSelectAll() {
    setSelectedIds(allVisibleSelected ? [] : visibleMessages.map((message) => message.id));
  }

  function toggleStar(id: string) {
    setMessages((current) => current.map((message) => message.id === id ? { ...message, starred: !message.starred } : message));
  }

  function openMessage(message: Message) {
    setOpenedMessage(message);
    setMessages((current) => current.map((item) => item.id === message.id ? { ...item, unread: false } : item));
  }

  function moveSelected(destination: "Archive" | "Trash") {
    if (folder === "Trash" && destination === "Trash") {
      setMessages((current) => current.filter((message) => !selectedVisibleIds.includes(message.id)));
    } else {
      setMessages((current) => current.map((message) => selectedVisibleIds.includes(message.id) ? { ...message, folder: destination } : message));
    }
    setSelectedIds([]);
  }

  function sendMessage(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!recipient.trim() || !subject.trim()) return;
    const newMessage: Message = {
      id: `local-compose-${Date.now()}`,
      sender: "You",
      address: recipient,
      subject,
      preview: body || `Sent to ${recipient}`,
      body: body || `Sent to ${recipient}`,
      date: "Just now",
      category: "Primary",
      folder: "Sent",
      unread: false,
      starred: false,
      initials: "Y",
      avatar: "blue",
    };
    setMessages((current) => [newMessage, ...current]);
    setFolder("Sent");
    setOpenedMessage(null);
    setComposeOpen(false);
    setRecipient("");
    setSubject("");
    setBody("");
  }

  function startReply(message: Message, forward = false) {
    setRecipient(message.address);
    setSubject(`${forward ? "Fwd" : "Re"}: ${message.subject}`);
    setComposeOpen(true);
  }

  return (
    <div className="gmail-app" data-window-id={windowId}>
      <header className="gmail-topbar">
        <button className="gmail-icon-button gmail-menu-button" onClick={() => setSidebarOpen((open) => !open)} aria-label="Toggle mail folders">
          <Menu size={18} />
        </button>
        <div className="gmail-brand"><span className="gmail-brand-mark"><MailPlus size={17} /></span><span>Northstar<span className="gmail-brand-light"> Mail</span></span></div>
        <label className="gmail-search">
          <Search size={17} />
          <input value={query} onChange={(event) => changeQuery(event.target.value)} placeholder="Search mail" aria-label="Search mail" />
          {query && <button type="button" onClick={() => changeQuery("")} aria-label="Clear search"><X size={15} /></button>}
        </label>
        <div className="gmail-top-actions">
          <span className="gmail-demo-badge"><i />Demo data</span>
          <button className="gmail-icon-button" aria-label="Settings"><Settings2 size={17} /></button>
          <button className="gmail-profile" aria-label="Account">J</button>
        </div>
      </header>

      {sidebarOpen && <button className="gmail-sidebar-backdrop" onClick={() => setSidebarOpen(false)} aria-label="Close mail folders" />}
      <div className="gmail-body">
        <aside className={`gmail-sidebar ${sidebarOpen ? "is-open" : ""}`}>
          <button className="gmail-compose-button" onClick={() => setComposeOpen(true)}><MailPlus size={17} />Compose</button>
          <nav className="gmail-folder-list" aria-label="Mail folders">
            {folders.map(({ name, icon: Icon }) => (
              <button key={name} className={`gmail-folder ${folder === name ? "is-active" : ""}`} onClick={() => changeFolder(name)}>
                <Icon size={16} strokeWidth={1.8} /><span>{name}</span>
                {name === "Inbox" && unreadCount > 0 && <span className="gmail-unread-count">{unreadCount}</span>}
              </button>
            ))}
          </nav>
          <div className="gmail-label-heading"><span>Labels</span><button aria-label="Add label">+</button></div>
          <button className="gmail-label-item"><i className="gmail-label-dot dot-work" />Work</button>
          <button className="gmail-label-item"><i className="gmail-label-dot dot-personal" />Personal</button>
          <div className="gmail-sidebar-note"><span>Storage</span><strong>2.4 GB of 15 GB</strong><i><b /></i></div>
        </aside>

        <main className="gmail-content">
          <div className="gmail-content-heading">
            <div><p>MAILBOX</p><h1>{openedMessage ? "Message" : folder}</h1></div>
            <span className="gmail-demo-status"><i /> Local demo</span>
          </div>

          {mailboxState === "loading" ? (
            <section className="gmail-inbox" aria-busy="true">
              <div className="gmail-empty gmail-mailbox-state" role="status">
                <Inbox size={25} />
                <strong>Loading mailbox</strong>
                <span>Fetching messages from LATCH.</span>
              </div>
            </section>
          ) : mailboxState === "error" ? (
            <section className="gmail-inbox">
              <div className="gmail-empty gmail-mailbox-state" role="alert">
                <Inbox size={25} />
                <strong>Couldn’t load your mailbox</strong>
                <span>{mailboxError}</span>
                <button onClick={retryMailboxLoad}>Try again</button>
              </div>
            </section>
          ) : openedMessage ? (
            <section className="gmail-message-view">
              <div className="gmail-toolbar">
                <button className="gmail-icon-button" onClick={() => setOpenedMessage(null)} aria-label="Back to messages"><ArrowLeft size={17} /></button>
                <span className="gmail-toolbar-spacer" />
                <button className="gmail-icon-button" onClick={() => { setMessages((current) => current.map((message) => message.id === openedMessage.id ? { ...message, folder: "Archive" } : message)); setOpenedMessage(null); }} aria-label="Archive message"><Archive size={16} /></button>
                <button className="gmail-icon-button" onClick={() => { setMessages((current) => current.map((message) => message.id === openedMessage.id ? { ...message, folder: "Trash" } : message)); setOpenedMessage(null); }} aria-label="Delete message"><Trash2 size={16} /></button>
                <button className="gmail-icon-button" aria-label="More message actions"><MoreHorizontal size={17} /></button>
              </div>
              <article className="gmail-message">
                <div className="gmail-subject-line"><h2>{openedMessage.subject}</h2><span>{openedMessage.category}</span></div>
                <div className="gmail-sender-line">
                  <span className={`gmail-avatar ${openedMessage.avatar}`}>{openedMessage.initials}</span>
                  <div><strong>{openedMessage.sender}</strong><small>{openedMessage.address}</small></div>
                  <time>{openedMessage.date}</time>
                </div>
                <p className="gmail-message-body">{openedMessage.body}</p>
                <div className="gmail-reply-actions">
                  <button onClick={() => startReply(openedMessage)}>Reply</button>
                  <button onClick={() => startReply(openedMessage, true)}>Forward</button>
                </div>
              </article>
            </section>
          ) : (
            <section className="gmail-inbox">
              <div className="gmail-toolbar">
                <label className="gmail-checkbox"><input type="checkbox" checked={allVisibleSelected} onChange={toggleSelectAll} aria-label="Select all messages" /><span /></label>
                {selectedVisibleIds.length ? (
                  <>
                    <button className="gmail-icon-button" onClick={() => moveSelected("Archive")} aria-label="Archive selected"><Archive size={16} /></button>
                    <button className="gmail-icon-button" onClick={() => moveSelected("Trash")} aria-label="Delete selected"><Trash2 size={16} /></button>
                    <span className="gmail-selected-count">{selectedVisibleIds.length} selected</span>
                  </>
                ) : (
                  <>
                    <button className="gmail-icon-button" onClick={retryMailboxLoad} aria-label="Refresh mailbox"><RefreshCw size={15} /></button>
                    <button className="gmail-icon-button" aria-label="More inbox actions"><MoreHorizontal size={17} /></button>
                  </>
                )}
                <span className="gmail-toolbar-spacer" />
                <span className="gmail-message-count">{visibleMessages.length ? `1–${visibleMessages.length} of ${visibleMessages.length}` : "0 messages"}</span>
                <button className="gmail-icon-button gmail-page-button" aria-label="Previous page"><ChevronLeft size={16} /></button>
                <button className="gmail-icon-button gmail-page-button" aria-label="Next page"><ChevronRight size={16} /></button>
              </div>

              {folder === "Inbox" && <div className="gmail-categories" role="tablist" aria-label="Inbox categories">
                {categories.map((item) => <button key={item} role="tab" aria-selected={category === item} className={`gmail-category gmail-category-${item.toLowerCase()} ${category === item ? "is-selected" : ""}`} onClick={() => changeCategory(item)}>
                  <span className="gmail-category-icon">{item === "Primary" ? <Inbox size={15} /> : item === "Updates" ? <ChevronDown size={15} /> : <Star size={15} />}</span>
                  <span><strong>{item}</strong><small>{item === "Primary" ? "Personal and important" : item === "Updates" ? "Receipts and notifications" : "Offers and newsletters"}</small></span>
                </button>)}
              </div>}

              <div className="gmail-message-list">
                {visibleMessages.map((message) => (
                  <div key={message.id} className={`gmail-row ${message.unread ? "is-unread" : ""} ${selectedIds.includes(message.id) ? "is-checked" : ""}`}>
                    <label className="gmail-checkbox"><input type="checkbox" checked={selectedIds.includes(message.id)} onChange={() => toggleSelected(message.id)} aria-label={`Select message from ${message.sender}`} /><span /></label>
                    <button className={`gmail-star ${message.starred ? "is-starred" : ""}`} onClick={() => toggleStar(message.id)} aria-label={message.starred ? "Remove star" : "Star message"}><Star size={16} /></button>
                    <button className="gmail-row-open" onClick={() => openMessage(message)} aria-label={`Open ${message.subject} from ${message.sender}`}>
                      <span className="gmail-row-sender">{message.sender}</span>
                      <span className="gmail-row-summary"><strong>{message.subject}</strong><span> — {message.preview}</span></span>
                    </button>
                    <time className="gmail-row-date">{message.date}</time>
                  </div>
                ))}
                {visibleMessages.length === 0 && (
                  <div className="gmail-empty">
                    <Inbox size={25} />
                    <strong>{messages.length === 0 ? "Your mailbox is empty" : "No messages here"}</strong>
                    <span>{messages.length === 0 ? "There are no messages in this mailbox yet." : "Try another folder or search."}</span>
                  </div>
                )}
              </div>
              <footer className="gmail-list-footer">You’re all caught up <span>✦</span></footer>
            </section>
          )}
        </main>
      </div>

      {composeOpen && <div className="gmail-compose-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) setComposeOpen(false); }}>
        <form className="gmail-compose" onSubmit={sendMessage} aria-label="Compose message">
          <div className="gmail-compose-title"><strong>New message</strong><button type="button" onClick={() => setComposeOpen(false)} aria-label="Close compose"><X size={16} /></button></div>
          <label><span>To</span><input value={recipient} onChange={(event) => setRecipient(event.target.value)} type="email" required autoFocus placeholder="name@example.com" /></label>
          <label><span>Subject</span><input value={subject} onChange={(event) => setSubject(event.target.value)} required placeholder="Add a subject" /></label>
          <textarea value={body} onChange={(event) => setBody(event.target.value)} placeholder="Write a message…" aria-label="Message body" />
          <div className="gmail-compose-footer"><button type="submit">Send <Send size={14} /></button><span>Saved in this demo only</span><button type="button" className="gmail-discard" onClick={() => setComposeOpen(false)} aria-label="Discard message"><Trash2 size={16} /></button></div>
        </form>
      </div>}
    </div>
  );
}
