// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetVOrgVisibleConfigsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchGetVOrgVisibleConfigsResponseBody body;

    public static BatchGetVOrgVisibleConfigsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchGetVOrgVisibleConfigsResponse self = new BatchGetVOrgVisibleConfigsResponse();
        return TeaModel.build(map, self);
    }

    public BatchGetVOrgVisibleConfigsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchGetVOrgVisibleConfigsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchGetVOrgVisibleConfigsResponse setBody(BatchGetVOrgVisibleConfigsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchGetVOrgVisibleConfigsResponseBody getBody() {
        return this.body;
    }

}
