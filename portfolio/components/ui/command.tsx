import * as Dialog from "@radix-ui/react-dialog";
import { Command as Menu } from "cmdk";
import { Search, X } from "lucide-react";

// Local shadcn/ui Command composition, styled with the NEXUS tokens.
export function CommandDialog({
  open,
  onOpenChange,
  actions,
}: {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  actions: Record<string, () => void>;
}) {
  return (
    <Dialog.Root open={open} onOpenChange={onOpenChange}>
      <Dialog.Portal>
        <Dialog.Overlay className="overlay" />
        <Dialog.Content className="palette">
          <Dialog.Title className="sr-only">Command palette</Dialog.Title>
          <Dialog.Description className="sr-only">
            Choose a destination or action
          </Dialog.Description>
          <Menu label="Navigation">
            <div className="flex items-center gap-3 border-b border-white/10 px-5">
              <Search size={19} />
              <Menu.Input
                placeholder="Search commands…"
                className="min-w-0 flex-1 py-5 outline-none"
              />
              <Dialog.Close aria-label="Close commands">
                <X size={18} />
              </Dialog.Close>
            </div>
            <Menu.List className="p-2">
              <Menu.Empty className="p-5">No matching commands.</Menu.Empty>
              {Object.entries(actions).map(([name, run]) => (
                <Menu.Item
                  key={name}
                  onSelect={() => {
                    onOpenChange(false);
                    requestAnimationFrame(run);
                  }}
                >
                  {name}
                </Menu.Item>
              ))}
            </Menu.List>
          </Menu>
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
