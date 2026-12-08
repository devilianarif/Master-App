export function safeRelativePath(value) {
  if(typeof value!=="string"||!value||value.length>1024||/[\x00-\x1f\\:*?"<>|%]/.test(value)||value.startsWith("/"))return false;
  return value.split("/").every(p=>p&&p!=="."&&p!==".."&&!/[. ]$/.test(p)&&!(/^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)/i.test(p)));
}
