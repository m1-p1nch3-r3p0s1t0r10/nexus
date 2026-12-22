import NextAuth from "next-auth";
import GitHub from "next-auth/providers/github";

const allowedUsers = new Set(
  (process.env.NEXUS_ALLOWED_USERS ?? "")
    .split(",")
    .map((login) => login.trim().toLowerCase())
    .filter(Boolean),
);

export const { handlers, auth, signIn, signOut } = NextAuth({
  secret: process.env.AUTH_SECRET,
  trustHost: process.env.AUTH_TRUST_HOST === "true",
  session: { strategy: "jwt" },
  pages: { signIn: "/login" },
  providers: [
    GitHub({
      clientId: process.env.AUTH_GITHUB_ID ?? "",
      clientSecret: process.env.AUTH_GITHUB_SECRET ?? "",
    }),
  ],
  callbacks: {
    async signIn({ profile }) {
      const login = profile && typeof profile.login === "string" ? profile.login.toLowerCase() : "";
      return login.length > 0 && allowedUsers.has(login);
    },
    async jwt({ token, profile }) {
      if (profile && typeof profile.login === "string") token.githubLogin = profile.login;
      return token;
    },
    async session({ session, token }) {
      if (session.user && typeof token.githubLogin === "string") session.user.githubLogin = token.githubLogin;
      return session;
    },
  },
});
