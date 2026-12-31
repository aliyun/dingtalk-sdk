// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkoauth2_1_0.models;

import com.aliyun.tea.*;

public class BatchQueryAppPermissionStatusesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchQueryAppPermissionStatusesResponseBody body;

    public static BatchQueryAppPermissionStatusesResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryAppPermissionStatusesResponse self = new BatchQueryAppPermissionStatusesResponse();
        return TeaModel.build(map, self);
    }

    public BatchQueryAppPermissionStatusesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchQueryAppPermissionStatusesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchQueryAppPermissionStatusesResponse setBody(BatchQueryAppPermissionStatusesResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchQueryAppPermissionStatusesResponseBody getBody() {
        return this.body;
    }

}
