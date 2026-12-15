// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListAppPermissionsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListAppPermissionsResponseBody body;

    public static ListAppPermissionsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListAppPermissionsResponse self = new ListAppPermissionsResponse();
        return TeaModel.build(map, self);
    }

    public ListAppPermissionsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListAppPermissionsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListAppPermissionsResponse setBody(ListAppPermissionsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListAppPermissionsResponseBody getBody() {
        return this.body;
    }

}
