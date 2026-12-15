// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkyida_2_0.models;

import com.aliyun.tea.*;

public class FileUploadCallbackRequest extends TeaModel {
    @NameInMap("businessType")
    public String businessType;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>example.txt</p>
     */
    @NameInMap("fileName")
    public String fileName;

    @NameInMap("fileSize")
    public Long fileSize;

    @NameInMap("fileSource")
    public String fileSource;

    @NameInMap("formUuid")
    public String formUuid;

    @NameInMap("language")
    public String language;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("objectName")
    public String objectName;

    @NameInMap("procInstId")
    public String procInstId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("systemToken")
    public String systemToken;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("uploadToken")
    public String uploadToken;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("userId")
    public String userId;

    public static FileUploadCallbackRequest build(java.util.Map<String, ?> map) throws Exception {
        FileUploadCallbackRequest self = new FileUploadCallbackRequest();
        return TeaModel.build(map, self);
    }

    public FileUploadCallbackRequest setBusinessType(String businessType) {
        this.businessType = businessType;
        return this;
    }
    public String getBusinessType() {
        return this.businessType;
    }

    public FileUploadCallbackRequest setFileName(String fileName) {
        this.fileName = fileName;
        return this;
    }
    public String getFileName() {
        return this.fileName;
    }

    public FileUploadCallbackRequest setFileSize(Long fileSize) {
        this.fileSize = fileSize;
        return this;
    }
    public Long getFileSize() {
        return this.fileSize;
    }

    public FileUploadCallbackRequest setFileSource(String fileSource) {
        this.fileSource = fileSource;
        return this;
    }
    public String getFileSource() {
        return this.fileSource;
    }

    public FileUploadCallbackRequest setFormUuid(String formUuid) {
        this.formUuid = formUuid;
        return this;
    }
    public String getFormUuid() {
        return this.formUuid;
    }

    public FileUploadCallbackRequest setLanguage(String language) {
        this.language = language;
        return this;
    }
    public String getLanguage() {
        return this.language;
    }

    public FileUploadCallbackRequest setObjectName(String objectName) {
        this.objectName = objectName;
        return this;
    }
    public String getObjectName() {
        return this.objectName;
    }

    public FileUploadCallbackRequest setProcInstId(String procInstId) {
        this.procInstId = procInstId;
        return this;
    }
    public String getProcInstId() {
        return this.procInstId;
    }

    public FileUploadCallbackRequest setSystemToken(String systemToken) {
        this.systemToken = systemToken;
        return this;
    }
    public String getSystemToken() {
        return this.systemToken;
    }

    public FileUploadCallbackRequest setUploadToken(String uploadToken) {
        this.uploadToken = uploadToken;
        return this;
    }
    public String getUploadToken() {
        return this.uploadToken;
    }

    public FileUploadCallbackRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
