// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class BatchChangePrivateStorageOpenAppsResponseBody extends TeaModel {
    @NameInMap("deletedClientIds")
    public java.util.List<String> deletedClientIds;

    @NameInMap("failures")
    public java.util.List<BatchChangePrivateStorageOpenAppsResponseBodyFailures> failures;

    @NameInMap("savedClientIds")
    public java.util.List<String> savedClientIds;

    public static BatchChangePrivateStorageOpenAppsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchChangePrivateStorageOpenAppsResponseBody self = new BatchChangePrivateStorageOpenAppsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchChangePrivateStorageOpenAppsResponseBody setDeletedClientIds(java.util.List<String> deletedClientIds) {
        this.deletedClientIds = deletedClientIds;
        return this;
    }
    public java.util.List<String> getDeletedClientIds() {
        return this.deletedClientIds;
    }

    public BatchChangePrivateStorageOpenAppsResponseBody setFailures(java.util.List<BatchChangePrivateStorageOpenAppsResponseBodyFailures> failures) {
        this.failures = failures;
        return this;
    }
    public java.util.List<BatchChangePrivateStorageOpenAppsResponseBodyFailures> getFailures() {
        return this.failures;
    }

    public BatchChangePrivateStorageOpenAppsResponseBody setSavedClientIds(java.util.List<String> savedClientIds) {
        this.savedClientIds = savedClientIds;
        return this;
    }
    public java.util.List<String> getSavedClientIds() {
        return this.savedClientIds;
    }

    public static class BatchChangePrivateStorageOpenAppsResponseBodyFailures extends TeaModel {
        @NameInMap("clientId")
        public String clientId;

        @NameInMap("code")
        public String code;

        @NameInMap("message")
        public String message;

        @NameInMap("operation")
        public String operation;

        public static BatchChangePrivateStorageOpenAppsResponseBodyFailures build(java.util.Map<String, ?> map) throws Exception {
            BatchChangePrivateStorageOpenAppsResponseBodyFailures self = new BatchChangePrivateStorageOpenAppsResponseBodyFailures();
            return TeaModel.build(map, self);
        }

        public BatchChangePrivateStorageOpenAppsResponseBodyFailures setClientId(String clientId) {
            this.clientId = clientId;
            return this;
        }
        public String getClientId() {
            return this.clientId;
        }

        public BatchChangePrivateStorageOpenAppsResponseBodyFailures setCode(String code) {
            this.code = code;
            return this;
        }
        public String getCode() {
            return this.code;
        }

        public BatchChangePrivateStorageOpenAppsResponseBodyFailures setMessage(String message) {
            this.message = message;
            return this;
        }
        public String getMessage() {
            return this.message;
        }

        public BatchChangePrivateStorageOpenAppsResponseBodyFailures setOperation(String operation) {
            this.operation = operation;
            return this;
        }
        public String getOperation() {
            return this.operation;
        }

    }

}
