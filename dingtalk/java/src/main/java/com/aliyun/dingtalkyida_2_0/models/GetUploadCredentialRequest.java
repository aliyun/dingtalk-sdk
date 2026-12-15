// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkyida_2_0.models;

import com.aliyun.tea.*;

public class GetUploadCredentialRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>application/pdf</p>
     */
    @NameInMap("contentType")
    public String contentType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>合同附件.pdf</p>
     */
    @NameInMap("fileName")
    public String fileName;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>1048576</p>
     */
    @NameInMap("fileSize")
    public Long fileSize;

    /**
     * <strong>example:</strong>
     * <p>FORM-5A6B7C8D9E0F1G2H3I4J</p>
     */
    @NameInMap("formUuid")
    public String formUuid;

    @NameInMap("procInstId")
    public String procInstId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>9VB66B81XXXXXXXXXXXXXXXXXXXXXXXX</p>
     */
    @NameInMap("systemToken")
    public String systemToken;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>zhangsan123</p>
     */
    @NameInMap("userId")
    public String userId;

    public static GetUploadCredentialRequest build(java.util.Map<String, ?> map) throws Exception {
        GetUploadCredentialRequest self = new GetUploadCredentialRequest();
        return TeaModel.build(map, self);
    }

    public GetUploadCredentialRequest setContentType(String contentType) {
        this.contentType = contentType;
        return this;
    }
    public String getContentType() {
        return this.contentType;
    }

    public GetUploadCredentialRequest setFileName(String fileName) {
        this.fileName = fileName;
        return this;
    }
    public String getFileName() {
        return this.fileName;
    }

    public GetUploadCredentialRequest setFileSize(Long fileSize) {
        this.fileSize = fileSize;
        return this;
    }
    public Long getFileSize() {
        return this.fileSize;
    }

    public GetUploadCredentialRequest setFormUuid(String formUuid) {
        this.formUuid = formUuid;
        return this;
    }
    public String getFormUuid() {
        return this.formUuid;
    }

    public GetUploadCredentialRequest setProcInstId(String procInstId) {
        this.procInstId = procInstId;
        return this;
    }
    public String getProcInstId() {
        return this.procInstId;
    }

    public GetUploadCredentialRequest setSystemToken(String systemToken) {
        this.systemToken = systemToken;
        return this;
    }
    public String getSystemToken() {
        return this.systemToken;
    }

    public GetUploadCredentialRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
