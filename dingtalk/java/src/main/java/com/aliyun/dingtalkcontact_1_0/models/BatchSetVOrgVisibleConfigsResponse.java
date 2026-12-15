// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetVOrgVisibleConfigsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchSetVOrgVisibleConfigsResponseBody body;

    public static BatchSetVOrgVisibleConfigsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchSetVOrgVisibleConfigsResponse self = new BatchSetVOrgVisibleConfigsResponse();
        return TeaModel.build(map, self);
    }

    public BatchSetVOrgVisibleConfigsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchSetVOrgVisibleConfigsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchSetVOrgVisibleConfigsResponse setBody(BatchSetVOrgVisibleConfigsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchSetVOrgVisibleConfigsResponseBody getBody() {
        return this.body;
    }

}
