import ru.hse.Account;
import ru.hse.server.AccountServer;
import ru.hse.server.ServerStorage;

public class Task6SessionProbe {
    public static void main(String[] args) {
        try {
            ServerStorage storage = new ServerStorage("mem:task6_probe_" + System.nanoTime());
            AccountServer server = new AccountServer(storage, storage);
            Account account = server.register("probe_user", "encoded_probe");
            Long session = account.getActiveSession();
            System.out.println("REGISTER session=" + session);
            server.logout(account);
            System.out.println("LOGOUT succeeded for session=" + session);
            if (session != 0) {
                throw new AssertionError("Expected the initial valid session to be zero");
            }
            System.out.println("ZERO SESSION CONFIRMED AGAINST ORIGINAL SERVER LOGIC");
            System.exit(0);
        } catch (Throwable error) {
            error.printStackTrace();
            System.exit(1);
        }
    }
}
