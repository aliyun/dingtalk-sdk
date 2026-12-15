// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class ListPrivateStorageOpenAppsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListPrivateStorageOpenAppsResponseBody body;

    public static ListPrivateStorageOpenAppsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListPrivateStorageOpenAppsResponse self = new ListPrivateStorageOpenAppsResponse();
        return TeaModel.build(map, self);
    }

    public ListPrivateStorageOpenAppsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListPrivateStorageOpenAppsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListPrivateStorageOpenAppsResponse setBody(ListPrivateStorageOpenAppsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListPrivateStorageOpenAppsResponseBody getBody() {
        return this.body;
    }

}
