// capcut_move_export: move a finished export (any size) from this computer into a synced folder (Google Drive, Dropbox, OneDrive...).
// Scoped: fixed sources, no system or AppData destinations. The launcher sets CAPCUT_MOVE_FROM to the real Videos,
// Downloads and Desktop folders (they may live in OneDrive) plus CapCut's export folder.
import { z } from "zod";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import fs from 'node:fs';
import fsp from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
const roots = (v: string) => v.split(';').filter(Boolean).map(r => path.resolve(r).toLowerCase() + path.sep);
const inside = (p: string, rs: string[]) => rs.some(r => (p.toLowerCase() + path.sep).startsWith(r));
const HOME = os.homedir();
const MAC = process.platform === 'darwin';
const inHome = (...parts: string[]) => parts.map(x => path.join(HOME, x)).join(';');
const FROM = roots(process.env.CAPCUT_MOVE_FROM
    || (MAC ? inHome('Movies', 'Downloads', 'Desktop', 'Documents') : `${HOME}\\Videos;${HOME}\\Downloads;${HOME}\\Desktop`));
const SYS = (process.env.SystemDrive || 'C:').toLowerCase() + path.sep;
const BLOCKED = roots(`${HOME}\\AppData`); // holds the Startup folder and app settings
// macOS: ~/Library holds LaunchAgents and app settings, but Google Drive, Dropbox and OneDrive (CloudStorage) and
// iCloud Drive (Mobile Documents) live inside it, so those two are let back in. Hidden folders such as ~/.ssh stay out.
const MAC_LIBRARY = roots(path.join(HOME, 'Library'));
const MAC_CLOUD = roots(inHome('Library/CloudStorage', 'Library/Mobile Documents'));
const macDest = (p: string) =>
    (inside(p, roots(HOME)) && !path.relative(HOME, p).startsWith('.') && (!inside(p, MAC_LIBRARY) || inside(p, MAC_CLOUD)))
    || /^\/volumes\/[^/]+\//.test(p.toLowerCase() + path.sep);  // external drives
// Destinations: any non-system drive (G:, D:, USB...) or the user's own folder (Dropbox, OneDrive, Box, Documents...).
// On a Mac: inside the home folder (not Library, apart from the cloud folders) or an external drive under /Volumes.
const realOr = (r: string) => { try { return fs.realpathSync(r); } catch { return r; } };
// CAPCUT_MOVE_TO folders count both as written and as their real path, so a linked folder still matches its own files.
export const allowedDest =(p: string) => process.env.CAPCUT_MOVE_TO ? inside(p, roots(process.env.CAPCUT_MOVE_TO + ';' + process.env.CAPCUT_MOVE_TO.split(';').map(realOr).join(';')))
    : MAC ? macDest(p)
    : !inside(p, BLOCKED) && (!(p.toLowerCase() + path.sep).startsWith(SYS) || inside(p, roots(HOME)));
// The rule above reads the path as written, so a link (a Windows junction, a Mac symlink, /Volumes/Macintosh HD -> /)
// could carry the file into a blocked folder. Resolve the deepest folder that exists and check the real path too.
export const destAllowed = (p: string) => {
    let base = p;
    while (!fs.existsSync(base) && path.dirname(base) !== base) base = path.dirname(base);
    let real: string;
    try { real = path.join(fs.realpathSync(base), path.relative(base, p)); } catch { return false; }
    if (!allowedDest(p) || !allowedDest(real)) return false;
    // On a Mac, /Volumes counts as an external drive only when it is not the startup disk.
    return !MAC || !!process.env.CAPCUT_MOVE_TO || !/^\/volumes\//i.test(real) || fs.statSync(base).dev !== fs.statSync('/').dev;
};
const MoveSchema = z.object({
    file: z.string().min(3).describe('Absolute path of the exported file, e.g. C:\\Users\\you\\Videos\\My Video.mp4 or /Users/you/Movies/My Video.mp4'),
    destination_folder: z.string().min(3).describe('Absolute folder to put it in (Google Drive, Dropbox, OneDrive, another drive...), e.g. G:\\My Drive\\Content\\<Project>\\Exports'),
    new_name: z.string().regex(/^[^\\/:*?"<>|]+\.[A-Za-z0-9]{2,5}$/).optional().describe('Rename the file on the way (no folders). Defaults to the current name'),
    overwrite: z.boolean().default(false).describe('Replace a file with the same name in the destination'),
    keep_original: z.boolean().default(false).describe('Keep the original file after the copy is verified (default: delete it, i.e. a move)')
}).strict();
export function registerMoveTool(server: McpServer): void {
    server.registerTool('capcut_move_export', {
        title: 'Move export to a folder',
        description: `Move a finished video (any size) on this computer into another folder or drive (Google Drive, Dropbox, OneDrive, external drive...), verify the copy's size, then delete the original.
Use this for CapCut exports instead of sending files. Creates the destination folder if needed.
Source must be inside: ${FROM.join(' | ')}. Destination: any folder on a non-system drive, or inside ${HOME} (not AppData; on a Mac not Library, except Google Drive, Dropbox, OneDrive and iCloud Drive), or an external drive.`,
        inputSchema: MoveSchema,
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false }
    }, async (params: z.infer<typeof MoveSchema>) => {
        try {
            const src = path.resolve(params.file), dir = path.resolve(params.destination_folder);
            if (!inside(src, FROM)) throw new Error(`File is outside the allowed source folders: ${src}`);
            if (!destAllowed(dir)) throw new Error(`Destination not allowed (system folder or AppData): ${dir}`);
            const size = (await fsp.stat(src)).size;
            const out = path.join(dir, params.new_name || path.basename(src)), tmp = out + '.moving';
            if (fs.existsSync(out) && !params.overwrite) throw new Error(`${path.basename(out)} already exists in ${dir} (set overwrite=true to replace it)`);
            await fsp.mkdir(dir, { recursive: true });
            await fsp.copyFile(src, tmp);
            const copied = (await fsp.stat(tmp)).size;
            if (copied !== size) { await fsp.unlink(tmp); throw new Error(`Copy is ${copied} bytes, expected ${size}; original kept`); }
            await fsp.rm(out, { force: true });
            await fsp.rename(tmp, out);
            if (!params.keep_original) await fsp.unlink(src);
            const result = { output: out, bytes: size, original_deleted: !params.keep_original };
            return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }], structuredContent: result };
        }
        catch (error) {
            return { content: [{ type: 'text', text: `Error: ${error instanceof Error ? error.message : String(error)}` }], isError: true };
        }
    });
}
