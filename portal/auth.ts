import NextAuth from "next-auth";
import GitHub from "next-auth/providers/github";

const allowedUsers = new Set(
  (process.env.GITHUB_ALLOWED_USERS ?? "")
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
      clientId: process.env.GITHUB_CLIENT_ID ?? "",
      clientSecret: process.env.GITHUB_CLIENT_SECRET ?? "",
    }),
  ],
  callbacks: {
    async signIn({ profile }) {
      const login =
        profile && typeof profile.login === "string"
          ? profile.login.toLowerCase()
          : "";

      // Fail closed: no account can enter until an explicit allowlist is configured.
      return login.length > 0 && allowedUsers.has(login);
    },
    async jwt({ token, profile }) {
      if (profile && typeof profile.login === "string") {
        token.githubLogin = profile.login;
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user && typeof token.githubLogin === "string") {
        session.user.githubLogin = token.githubLogin;
      }
      return session;
    },
  },
});
