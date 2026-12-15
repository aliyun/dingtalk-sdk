// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class BatchChangePrivateStorageOpenAppsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchChangePrivateStorageOpenAppsResponseBody body;

    public static BatchChangePrivateStorageOpenAppsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchChangePrivateStorageOpenAppsResponse self = new BatchChangePrivateStorageOpenAppsResponse();
        return TeaModel.build(map, self);
    }

    public BatchChangePrivateStorageOpenAppsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchChangePrivateStorageOpenAppsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchChangePrivateStorageOpenAppsResponse setBody(BatchChangePrivateStorageOpenAppsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchChangePrivateStorageOpenAppsResponseBody getBody() {
        return this.body;
    }

}
