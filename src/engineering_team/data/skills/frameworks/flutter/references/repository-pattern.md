# Repository Pattern with Firestore

## Table of Contents
1. [Repository Fundamentals](#repository-fundamentals)
2. [Data Sources](#data-sources)
3. [Models & Mapping](#models--mapping)
4. [Error Handling](#error-handling)
5. [CRUD Operations](#crud-operations)
6. [Caching Strategy](#caching-strategy)
7. [Real-Time Streams](#real-time-streams)
8. [Testing Repositories](#testing-repositories)

---

## Repository Fundamentals

All remote data access goes through repositories. Cubits never touch Firestore, HTTP clients, or any data source directly.

### Architecture

```
Cubit → Repository (abstract) → RemoteDataSource (Firestore)
                               → LocalDataSource (cache)
```

### Abstract Repository

```dart
abstract class UserRepository {
  Future<User> getUserById(String id);
  Future<List<User>> getUsers();
  Future<void> createUser(User user);
  Future<void> updateUser(User user);
  Future<void> deleteUser(String id);
  Stream<List<User>> watchUsers();
}
```

### Concrete Implementation

```dart
class UserRepositoryImpl implements UserRepository {
  final UserRemoteDataSource _remoteDataSource;
  final UserLocalDataSource _localDataSource;

  UserRepositoryImpl({
    required UserRemoteDataSource remoteDataSource,
    required UserLocalDataSource localDataSource,
  })  : _remoteDataSource = remoteDataSource,
        _localDataSource = localDataSource;

  @override
  Future<User> getUserById(String id) async {
    try {
      final model = await _remoteDataSource.getUserById(id);
      _localDataSource.cacheUser(model);
      return model.toEntity();
    } on ServerException {
      try {
        final cached = await _localDataSource.getUserById(id);
        return cached.toEntity();
      } on CacheException {
        throw ServerFailure();
      }
    }
  }

  // ... other methods
}
```

### Key Rules

- Cubits depend on abstract `Repository`, never on the implementation
- Cubits never import `cloud_firestore` or any data source package
- Repositories catch **exceptions** from data sources and throw **failures** to cubits
- Models handle all serialization — entities are pure domain objects

---

## Data Sources

### Remote Data Source (Firestore)

```dart
abstract class UserRemoteDataSource {
  Future<UserModel> getUserById(String id);
  Future<List<UserModel>> getUsers();
  Future<void> createUser(UserModel user);
  Future<void> updateUser(UserModel user);
  Future<void> deleteUser(String id);
  Stream<List<UserModel>> watchUsers();
}

class UserRemoteDataSourceImpl implements UserRemoteDataSource {
  final FirebaseFirestore _firestore;

  UserRemoteDataSourceImpl({required FirebaseFirestore firestore})
      : _firestore = firestore;

  CollectionReference<Map<String, dynamic>> get _usersCollection =>
      _firestore.collection('users');

  @override
  Future<UserModel> getUserById(String id) async {
    try {
      final doc = await _usersCollection.doc(id).get();
      if (!doc.exists) {
        throw NotFoundException('User not found: $id');
      }
      return UserModel.fromFirestore(doc);
    } on FirebaseException catch (e) {
      throw ServerException(e.message ?? 'Firestore error');
    }
  }

  @override
  Future<List<UserModel>> getUsers() async {
    try {
      final snapshot = await _usersCollection
          .orderBy('createdAt', descending: true)
          .get();
      return snapshot.docs.map(UserModel.fromFirestore).toList();
    } on FirebaseException catch (e) {
      throw ServerException(e.message ?? 'Firestore error');
    }
  }

  @override
  Future<void> createUser(UserModel user) async {
    try {
      await _usersCollection.doc(user.id).set(user.toFirestore());
    } on FirebaseException catch (e) {
      throw ServerException(e.message ?? 'Firestore error');
    }
  }

  @override
  Future<void> updateUser(UserModel user) async {
    try {
      await _usersCollection.doc(user.id).update(user.toFirestore());
    } on FirebaseException catch (e) {
      throw ServerException(e.message ?? 'Firestore error');
    }
  }

  @override
  Future<void> deleteUser(String id) async {
    try {
      await _usersCollection.doc(id).delete();
    } on FirebaseException catch (e) {
      throw ServerException(e.message ?? 'Firestore error');
    }
  }

  @override
  Stream<List<UserModel>> watchUsers() {
    return _usersCollection
        .orderBy('createdAt', descending: true)
        .snapshots()
        .map((snapshot) =>
            snapshot.docs.map(UserModel.fromFirestore).toList());
  }
}
```

### Local Data Source (In-Memory Cache)

```dart
abstract class UserLocalDataSource {
  Future<UserModel> getUserById(String id);
  Future<List<UserModel>> getUsers();
  Future<void> cacheUser(UserModel user);
  Future<void> cacheUsers(List<UserModel> users);
  Future<void> removeUser(String id);
  void clearCache();
}

class UserLocalDataSourceImpl implements UserLocalDataSource {
  final Map<String, UserModel> _cache = {};

  @override
  Future<UserModel> getUserById(String id) async {
    final user = _cache[id];
    if (user == null) {
      throw CacheException('User not in cache: $id');
    }
    return user;
  }

  @override
  Future<List<UserModel>> getUsers() async {
    if (_cache.isEmpty) {
      throw CacheException('No users in cache');
    }
    return _cache.values.toList();
  }

  @override
  Future<void> cacheUser(UserModel user) async {
    _cache[user.id] = user;
  }

  @override
  Future<void> cacheUsers(List<UserModel> users) async {
    for (final user in users) {
      _cache[user.id] = user;
    }
  }

  @override
  Future<void> removeUser(String id) async {
    _cache.remove(id);
  }

  @override
  void clearCache() => _cache.clear();
}
```

---

## Models & Mapping

### Model with Firestore Serialization

```dart
class UserModel {
  final String id;
  final String name;
  final String email;
  final DateTime createdAt;

  const UserModel({
    required this.id,
    required this.name,
    required this.email,
    required this.createdAt,
  });

  /// Create from Firestore document snapshot.
  factory UserModel.fromFirestore(DocumentSnapshot<Map<String, dynamic>> doc) {
    final data = doc.data()!;
    return UserModel(
      id: doc.id,
      name: data['name'] as String,
      email: data['email'] as String,
      createdAt: (data['createdAt'] as Timestamp).toDate(),
    );
  }

  /// Convert to Firestore document data.
  Map<String, dynamic> toFirestore() {
    return {
      'name': name,
      'email': email,
      'createdAt': Timestamp.fromDate(createdAt),
    };
  }

  /// Map to domain entity.
  User toEntity() {
    return User(
      id: id,
      name: name,
      email: email,
      createdAt: createdAt,
    );
  }

  /// Create from domain entity.
  factory UserModel.fromEntity(User user) {
    return UserModel(
      id: user.id,
      name: user.name,
      email: user.email,
      createdAt: user.createdAt,
    );
  }
}
```

### Domain Entity

```dart
/// Pure domain object — no Firestore imports, no serialization.
class User extends Equatable {
  final String id;
  final String name;
  final String email;
  final DateTime createdAt;

  const User({
    required this.id,
    required this.name,
    required this.email,
    required this.createdAt,
  });

  @override
  List<Object?> get props => [id, name, email, createdAt];
}
```

### Good vs Bad

```dart
// GOOD — Model handles serialization, entity is clean
final user = UserModel.fromFirestore(doc).toEntity();

// BAD — Firestore types leak into domain
class User {
  final Timestamp createdAt;  // Firestore type in domain!
}

// BAD — Cubit knows about Firestore
class UsersCubit extends Cubit<UsersState> {
  final FirebaseFirestore firestore;  // Direct dependency!
}
```

---

## Error Handling

Two layers of error handling keep responsibilities clear.

### Exceptions (Data Source Layer)

Thrown by data sources when operations fail.

```dart
class ServerException implements Exception {
  final String message;
  const ServerException(this.message);

  @override
  String toString() => 'ServerException: $message';
}

class CacheException implements Exception {
  final String message;
  const CacheException(this.message);

  @override
  String toString() => 'CacheException: $message';
}

class NotFoundException implements Exception {
  final String message;
  const NotFoundException(this.message);

  @override
  String toString() => 'NotFoundException: $message';
}
```

### Failures (Repository Layer)

Thrown by repositories — this is what cubits catch.

```dart
sealed class Failure extends Equatable {
  final String message;
  const Failure(this.message);

  @override
  List<Object?> get props => [message];
}

class ServerFailure extends Failure {
  const ServerFailure([super.message = 'Server error occurred']);
}

class CacheFailure extends Failure {
  const CacheFailure([super.message = 'Cache error occurred']);
}

class NotFoundFailure extends Failure {
  const NotFoundFailure([super.message = 'Resource not found']);
}
```

### Repository Try-Catch Pattern

```dart
@override
Future<User> getUserById(String id) async {
  try {
    final model = await _remoteDataSource.getUserById(id);
    _localDataSource.cacheUser(model);
    return model.toEntity();
  } on NotFoundException {
    throw NotFoundFailure('User $id not found');
  } on ServerException {
    // Fall back to cache
    try {
      final cached = await _localDataSource.getUserById(id);
      return cached.toEntity();
    } on CacheException {
      throw ServerFailure('Failed to fetch user and no cache available');
    }
  }
}
```

### Cubit Consuming Failures

```dart
class UserCubit extends Cubit<UserState> {
  final UserRepository _repository;

  UserCubit(this._repository) : super(const UserState());

  Future<void> loadUser(String id) async {
    emit(state.copyWith(status: UserStatus.loading));

    try {
      final user = await _repository.getUserById(id);
      emit(state.copyWith(status: UserStatus.success, user: user));
    } on NotFoundFailure {
      emit(state.copyWith(
        status: UserStatus.failure,
        errorMessage: 'User not found',
      ));
    } on ServerFailure catch (f) {
      emit(state.copyWith(
        status: UserStatus.failure,
        errorMessage: f.message,
      ));
    }
  }
}
```

---

## CRUD Operations

Full Firestore examples through the repository pattern.

### Get by ID

```dart
// Repository
@override
Future<User> getUserById(String id) async {
  try {
    final model = await _remoteDataSource.getUserById(id);
    _localDataSource.cacheUser(model);
    return model.toEntity();
  } on NotFoundException {
    throw NotFoundFailure('User $id not found');
  } on ServerException {
    try {
      final cached = await _localDataSource.getUserById(id);
      return cached.toEntity();
    } on CacheException {
      throw ServerFailure();
    }
  }
}

// Data source
@override
Future<UserModel> getUserById(String id) async {
  try {
    final doc = await _usersCollection.doc(id).get();
    if (!doc.exists) throw NotFoundException('User not found: $id');
    return UserModel.fromFirestore(doc);
  } on FirebaseException catch (e) {
    throw ServerException(e.message ?? 'Firestore error');
  }
}
```

### List

```dart
// Repository
@override
Future<List<User>> getUsers() async {
  try {
    final models = await _remoteDataSource.getUsers();
    _localDataSource.cacheUsers(models);
    return models.map((m) => m.toEntity()).toList();
  } on ServerException {
    try {
      final cached = await _localDataSource.getUsers();
      return cached.map((m) => m.toEntity()).toList();
    } on CacheException {
      throw ServerFailure();
    }
  }
}
```

### Create

```dart
// Repository
@override
Future<void> createUser(User user) async {
  try {
    final model = UserModel.fromEntity(user);
    await _remoteDataSource.createUser(model);
    _localDataSource.cacheUser(model);
  } on ServerException catch (e) {
    throw ServerFailure(e.message);
  }
}

// Data source
@override
Future<void> createUser(UserModel user) async {
  try {
    await _usersCollection.doc(user.id).set(user.toFirestore());
  } on FirebaseException catch (e) {
    throw ServerException(e.message ?? 'Firestore error');
  }
}
```

### Update

```dart
// Repository
@override
Future<void> updateUser(User user) async {
  try {
    final model = UserModel.fromEntity(user);
    await _remoteDataSource.updateUser(model);
    _localDataSource.cacheUser(model);
  } on ServerException catch (e) {
    throw ServerFailure(e.message);
  }
}
```

### Delete

```dart
// Repository
@override
Future<void> deleteUser(String id) async {
  try {
    await _remoteDataSource.deleteUser(id);
    _localDataSource.removeUser(id);
  } on ServerException catch (e) {
    throw ServerFailure(e.message);
  }
}
```

### Filtered Queries

```dart
// Data source — query with filters
Future<List<UserModel>> getUsersByRole(String role) async {
  try {
    final snapshot = await _usersCollection
        .where('role', isEqualTo: role)
        .orderBy('name')
        .get();
    return snapshot.docs.map(UserModel.fromFirestore).toList();
  } on FirebaseException catch (e) {
    throw ServerException(e.message ?? 'Firestore error');
  }
}

// Data source — paginated query
Future<List<UserModel>> getUsersPage({
  required int limit,
  DocumentSnapshot? startAfter,
}) async {
  try {
    var query = _usersCollection
        .orderBy('createdAt', descending: true)
        .limit(limit);

    if (startAfter != null) {
      query = query.startAfterDocument(startAfter);
    }

    final snapshot = await query.get();
    return snapshot.docs.map(UserModel.fromFirestore).toList();
  } on FirebaseException catch (e) {
    throw ServerException(e.message ?? 'Firestore error');
  }
}
```

---

## Caching Strategy

Repository coordinates local-first reads with remote fallback.

### Cache-on-Fetch Pattern

```dart
@override
Future<List<User>> getUsers() async {
  try {
    // 1. Fetch from remote
    final models = await _remoteDataSource.getUsers();
    // 2. Update cache
    _localDataSource.cacheUsers(models);
    // 3. Return fresh data
    return models.map((m) => m.toEntity()).toList();
  } on ServerException {
    // 4. Fall back to cache on failure
    try {
      final cached = await _localDataSource.getUsers();
      return cached.map((m) => m.toEntity()).toList();
    } on CacheException {
      throw ServerFailure('No data available');
    }
  }
}
```

### Cache Invalidation on Write

```dart
@override
Future<void> deleteUser(String id) async {
  try {
    await _remoteDataSource.deleteUser(id);
    // Remove from cache immediately
    _localDataSource.removeUser(id);
  } on ServerException catch (e) {
    throw ServerFailure(e.message);
  }
}

@override
Future<void> updateUser(User user) async {
  try {
    final model = UserModel.fromEntity(user);
    await _remoteDataSource.updateUser(model);
    // Update cache with fresh data
    _localDataSource.cacheUser(model);
  } on ServerException catch (e) {
    throw ServerFailure(e.message);
  }
}
```

### When to Use Caching

| Scenario | Cache? | Reason |
|----------|--------|--------|
| User profile (read often, changes rarely) | Yes | Reduces reads, fast display |
| Chat messages (real-time) | No | Use streams instead |
| Settings/preferences | Yes | Nearly static data |
| Search results | No | Varies per query |

---

## Real-Time Streams

Expose Firestore `snapshots()` through the repository as typed streams.

### Data Source Stream

```dart
// Remote data source
@override
Stream<List<UserModel>> watchUsers() {
  return _usersCollection
      .orderBy('createdAt', descending: true)
      .snapshots()
      .map((snapshot) =>
          snapshot.docs.map(UserModel.fromFirestore).toList());
}

// Filtered stream
Stream<List<UserModel>> watchUsersByRole(String role) {
  return _usersCollection
      .where('role', isEqualTo: role)
      .snapshots()
      .map((snapshot) =>
          snapshot.docs.map(UserModel.fromFirestore).toList());
}

// Single document stream
Stream<UserModel> watchUser(String id) {
  return _usersCollection.doc(id).snapshots().map((doc) {
    if (!doc.exists) throw NotFoundException('User not found: $id');
    return UserModel.fromFirestore(doc);
  });
}
```

### Repository Stream

```dart
@override
Stream<List<User>> watchUsers() {
  return _remoteDataSource.watchUsers().map(
    (models) => models.map((m) => m.toEntity()).toList(),
  );
}
```

### Cubit with StreamSubscription

```dart
class UsersCubit extends Cubit<UsersState> {
  final UserRepository _repository;
  StreamSubscription<List<User>>? _subscription;

  UsersCubit(this._repository) : super(const UsersState());

  void watchUsers() {
    emit(state.copyWith(status: UsersStatus.loading));

    _subscription?.cancel();
    _subscription = _repository.watchUsers().listen(
      (users) {
        emit(state.copyWith(
          status: UsersStatus.success,
          users: users,
        ));
      },
      onError: (error) {
        emit(state.copyWith(
          status: UsersStatus.failure,
          errorMessage: error.toString(),
        ));
      },
    );
  }

  @override
  Future<void> close() {
    _subscription?.cancel();
    return super.close();
  }
}
```

---

## Testing Repositories

### Setup

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';

class MockUserRemoteDataSource extends Mock
    implements UserRemoteDataSource {}

class MockUserLocalDataSource extends Mock
    implements UserLocalDataSource {}

void main() {
  late UserRepositoryImpl repository;
  late MockUserRemoteDataSource mockRemoteDataSource;
  late MockUserLocalDataSource mockLocalDataSource;

  setUp(() {
    mockRemoteDataSource = MockUserRemoteDataSource();
    mockLocalDataSource = MockUserLocalDataSource();
    repository = UserRepositoryImpl(
      remoteDataSource: mockRemoteDataSource,
      localDataSource: mockLocalDataSource,
    );
  });
```

### Test Success Path

```dart
  group('getUserById', () {
    const tId = '123';
    final tModel = UserModel(
      id: tId,
      name: 'Test User',
      email: 'test@example.com',
      createdAt: DateTime(2024, 1, 1),
    );
    final tUser = tModel.toEntity();

    test('returns user from remote and caches it', () async {
      // Arrange
      when(() => mockRemoteDataSource.getUserById(tId))
          .thenAnswer((_) async => tModel);
      when(() => mockLocalDataSource.cacheUser(tModel))
          .thenAnswer((_) async {});

      // Act
      final result = await repository.getUserById(tId);

      // Assert
      expect(result, equals(tUser));
      verify(() => mockRemoteDataSource.getUserById(tId)).called(1);
      verify(() => mockLocalDataSource.cacheUser(tModel)).called(1);
    });
```

### Test Cache Fallback

```dart
    test('returns cached user when remote fails', () async {
      // Arrange
      when(() => mockRemoteDataSource.getUserById(tId))
          .thenThrow(ServerException('No connection'));
      when(() => mockLocalDataSource.getUserById(tId))
          .thenAnswer((_) async => tModel);

      // Act
      final result = await repository.getUserById(tId);

      // Assert
      expect(result, equals(tUser));
      verify(() => mockLocalDataSource.getUserById(tId)).called(1);
    });
```

### Test Failure Path

```dart
    test('throws ServerFailure when remote and cache both fail', () async {
      // Arrange
      when(() => mockRemoteDataSource.getUserById(tId))
          .thenThrow(ServerException('No connection'));
      when(() => mockLocalDataSource.getUserById(tId))
          .thenThrow(CacheException('Not cached'));

      // Act & Assert
      expect(
        () => repository.getUserById(tId),
        throwsA(isA<ServerFailure>()),
      );
    });

    test('throws NotFoundFailure when user does not exist', () async {
      // Arrange
      when(() => mockRemoteDataSource.getUserById(tId))
          .thenThrow(NotFoundException('User not found'));

      // Act & Assert
      expect(
        () => repository.getUserById(tId),
        throwsA(isA<NotFoundFailure>()),
      );
    });
  });
}
```
