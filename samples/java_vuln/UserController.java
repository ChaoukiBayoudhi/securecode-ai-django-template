import java.sql.*;
public class UserController {
  public ResultSet find(Connection c, String u) throws Exception {
    return c.createStatement().executeQuery("SELECT * FROM users WHERE name='" + u + "'");
  }
}
